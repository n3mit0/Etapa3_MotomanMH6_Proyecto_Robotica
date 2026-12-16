from robodk.robolink import *   # API para comunicarte con RoboDK
from robodk.robomath import *   # Funciones matemáticas

ENTRADAS = {"START": 1, "STOP": 2, "RESET": 3, "HOME": 4, "R1": 5, "R2": 6}
SALIDAS  = {"IDLE": 1, "READY": 2, "RUN": 3, "WAIT": 4, "FAULT": 5, "DONE": 6}

#------------------------------------------------
# 1) Conexión a RoboDK e inicialización
#------------------------------------------------
RDK = Robolink()

robot = RDK.ItemUserPick("Selecciona un robot", ITEM_TYPE_ROBOT)
if not robot.Valid():
    raise Exception("No se ha seleccionado un robot válido.")

robot.setDO(SALIDAS["IDLE"], 1)

#------------------------------------------------
# 2) Frame y targets
#------------------------------------------------
frame_name = "Mesa"
frame = RDK.Item(frame_name, ITEM_TYPE_FRAME)
if not frame.Valid():
    raise Exception(f'No se encontró el Frame "{frame_name}" en la estación.')

def get_target(nombre):
    t = RDK.Item(nombre, ITEM_TYPE_TARGET)
    if not t.Valid():
        raise Exception(f"El target '{nombre}' no existe en la estación.")
    return t

# Ajusta los nombres si en tu estación se llaman diferente
home     = get_target("Home")
target_2 = get_target("Target 2")
target_3 = get_target("Target izq")
target_4 = get_target("Target arriba")
target_5 = get_target("Target der")

# Asignamos frame y herramienta activa
robot.setPoseFrame(frame)
robot.setPoseTool(robot.PoseTool())

# Ítem de la herramienta activa (necesario para agarrar objetos)
tool = robot.getLink(ITEM_TYPE_TOOL)
if not tool.Valid():
    raise Exception("No hay una herramienta (Tool) activa en el robot.")

# Velocidad y blending
robot.setSpeed(300)    # mm/s
robot.setRounding(5)   # sin blending: para encajar piezas conviene llegar exacto

#------------------------------------------------
# 3) Constantes (modifícalas cuando lo necesites)
#------------------------------------------------
d = 18               # mm: distancia que encaja la pieza (ajustable)
Z_LEVANTAR = -200    # mm respecto del tool: levantar / alejarse de la pieza
Z_ENCAJE   = 200 + d # mm respecto del tool: encajar la pieza

#------------------------------------------------
# 4) Funciones auxiliares
#------------------------------------------------
def agarrar():
    robot.Pause(500)
    tool.AttachClosest()

def soltar():
    robot.Pause(500)
    tool.DetachAll(frame)    # suelta todo y lo deja en el frame "Mesa"

# esto es para el boton de parada

class ParoSolicitado(Exception):
    """Se lanza al detectar STOP: corta la rutina en curso desde cualquier punto."""
    pass

def leer(nombre):
    # getDI devuelve texto ("0"/"1"); se compara con "1" porque "0" es verdadero en Python
    return 1 if str(robot.getDI(ENTRADAS[nombre])).strip() == "1" else 0

def check_stop():
    if leer("STOP"):
        robot.Stop()
        raise ParoSolicitado()

def esperar_fin():
    while robot.Busy():       # mientras el robot se mueve, vigila STOP
        check_stop()
        pause(0.02)

def mover_j(destino):
    check_stop()
    robot.MoveJ(destino, blocking=False)
    esperar_fin()

def mover_l(destino):
    check_stop()
    robot.MoveL(destino, blocking=False)
    esperar_fin()

def mover_tool_z(dz):
    mover_l(robot.Pose() * transl(0, 0, dz))

def levantar():
    mover_tool_z(Z_LEVANTAR)

def encajar():
    mover_tool_z(Z_ENCAJE)

#------------------------------------------------
# 5) Rutinas
#------------------------------------------------
def colocar_pieza(destino):
    mover_j(home)
    mover_j(target_2)
    mover_tool_z(50)       # bajar y agarrar
    agarrar()
    mover_tool_z(-50)      # subir al target
    levantar()
    mover_j(home)
    mover_j(destino)
    encajar()
    soltar()
    levantar()

def correr_rutina(n):
    match n:
        case 1:            # T y dos tubos
            colocar_pieza(target_3)
            colocar_pieza(target_5)
            mover_j(home)
        case 2:            # Unión (por ahora igual al caso 1)
            colocar_pieza(target_4)
            mover_j(home)
        case 3:            # Codo con ajuste a la izquierda
            colocar_pieza(target_3)
            mover_j(home)

def ejecutar(accion, *args):
    """Corre una acción con RUN activo. Devuelve False si STOP la interrumpió."""
    robot.setDO(SALIDAS["READY"], 0)
    robot.setDO(SALIDAS["RUN"], 1)
    try:
        accion(*args)
    except ParoSolicitado:
        robot.setDO(SALIDAS["RUN"], 0)       # READY queda en 0 hasta el RESET
        return False
    robot.setDO(SALIDAS["RUN"], 0)
    robot.setDO(SALIDAS["READY"], 0 if paro_activo else 1)
    return True

#------------------------------------------------
# 6) Programa principal
#------------------------------------------------
robot.setDO(SALIDAS["READY"], 1)
robot.setDO(SALIDAS["RUN"], 0)
robot.setDO(SALIDAS["DONE"], 0)

paro_activo = False      # STOP "enganchado": se libera con RESET
ant = {"START": 0, "HOME": 0, "RESET": 0}

while True:
    STOP = leer("STOP")
    ahora = {n: leer(n) for n in ("START", "HOME", "RESET")}
    flanco = {n: ahora[n] and not ant[n] for n in ahora}
    ant = ahora

    # STOP tiene prioridad: con STOP activo no se atiende nada más
    if STOP:
        if not paro_activo:
            paro_activo = True
            robot.Stop()
            robot.setDO(SALIDAS["RUN"], 0)
            robot.setDO(SALIDAS["READY"], 0)
        pause(0.05)
        continue

    # Robot parado: se atienden RESET, HOME y START
    if flanco["RESET"]:
        paro_activo = False
        robot.setDO(SALIDAS["DONE"], 0)
        robot.setDO(SALIDAS["READY"], 1)

    elif flanco["HOME"]:
        if not ejecutar(mover_j, home):
            paro_activo = True

    elif flanco["START"] and not paro_activo:
        rutina = leer("R1") | (leer("R2") << 1)    # selección leída al dar START
        if rutina != 0:                            # 0 = ninguna rutina seleccionada
            robot.setDO(SALIDAS["DONE"], 0)
            if ejecutar(correr_rutina, rutina):
                robot.setDO(SALIDAS["DONE"], 1)
            else:
                paro_activo = True

    pause(0.05)
