# -*- coding: utf-8 -*-
"""
programa_principal.py
Control Pick & Place para Yaskawa Motoman MH6 en RoboDK con E/S simuladas
y soporte para panel HMI externo en tkinter.
Requiere Python 3.10+ (usa match/case).
"""

from datetime import datetime
from robodk.robolink import (
    Robolink,
    ITEM_TYPE_ROBOT,
    ITEM_TYPE_FRAME,
    ITEM_TYPE_TARGET,
    ITEM_TYPE_TOOL,
    RUNMODE_SIMULATE,
)
from robodk.robomath import transl, pause


# =============================================================================
# 1) CONFIGURACIÓN DE E/S Y CONSTANTES MODIFICABLES
# =============================================================================
# Números de E/S en el controlador real (modifícalos según tu cableado)
ENTRADAS = {
    "START": 1,
    "STOP":  2,
    "RESET": 3,
    "HOME":  4,
    "R1":    5,
    "R2":    6,
}

SALIDAS = {
    "IDLE":  1,
    "READY": 2,
    "RUN":   3,
    "WAIT":  4,
    "FAULT": 5,
    "DONE":  6,
}

NOMBRES_RUTINAS = {
    0: "Ninguna",
    1: "T y dos tubos",
    2: "Unión",
    3: "Codo con ajuste a la izquierda",
}

# Parámetros geométricos y de movimiento
D_INICIAL = 18.0       # mm: distancia de encaje (modificable en vivo desde HMI)
Z_AGARRE = 50.0        # mm respecto al eje Z del tool para bajar a agarrar
Z_LEVANTAR = -200.0    # mm respecto al eje Z del tool para levantar/alejarse
VELOCIDAD_MM_S = 300   # mm/s
ROUNDING_MM = 5        # mm (usa 0 si necesitas parada exacta sin blending)

# Interrupción de movimiento ante STOP:
# True  -> movimientos no bloqueantes vigilando robot.Busy() y frenando con robot.Stop()
# False -> movimientos bloqueantes revisando STOP entre movimientos (respaldo)
STOP_EN_MOVIMIENTO = True

# Nombres de ítems en la estación de RoboDK
NOMBRE_FRAME = "Mesa"
NOMBRE_FRAME_PIEZA = "Pieza"
NOMBRE_TOOL = "Ventosas"

# Parámetros auxiliares de comunicación con el HMI
PARAM_ESTADO   = "HMI_ESTADO"
PARAM_LOG      = "HMI_LOG"
PARAM_PROGRESO = "HMI_PROGRESO"
PARAM_D        = "HMI_D"
PARAM_SALIR    = "HMI_SALIR"
MAX_LINEAS_LOG = 50


# =============================================================================
# 2) UTILIDADES DE CONVERSIÓN Y EXCEPCIONES
# =============================================================================
class ParoSolicitado(Exception):
    """Se lanza al detectar STOP: corta cualquier rutina o movimiento en curso."""
    pass


def a_bit(valor) -> int:
    """
    Convierte de forma segura el retorno de getDI() o getParam() a 0 o 1.
    Evita el error de evaluar la cadena "0" como True en Python.
    Acepta None, "", "0", "0.0", "1", "1.0", 0, 1.
    """
    if valor is None:
        return 0
    texto = str(valor).strip()
    if not texto:
        return 0
    try:
        return 1 if float(texto) != 0.0 else 0
    except ValueError:
        return 0


def get_target_en_frame(frame_padre, nombre_target):
    """
    Busca un target ÚNICAMENTE entre los hijos directos del frame indicado.
    Evita confusiones cuando existe otro target con el mismo nombre en otro frame.
    """
    for hijo in frame_padre.Childs():
        if hijo.Type() == ITEM_TYPE_TARGET and hijo.Name() == nombre_target:
            return hijo
    raise RuntimeError(
        f"El target '{nombre_target}' no existe como hijo del frame '{frame_padre.Name()}'."
    )


# =============================================================================
# 3) CONTROLADOR PRINCIPAL (SEPARADO PARA FACILITAR PRUEBAS CON MOCK)
# =============================================================================
class ControladorPickAndPlace:
    def __init__(self, rdk, robot, frame, tool, targets):
        self.rdk = rdk
        self.robot = robot
        self.frame = frame
        self.tool = tool
        self.targets = targets  # dict: home, agarre, izq, arriba, der

        self.d = float(D_INICIAL)
        self.paro_activo = False
        self.ant = {"START": 0, "HOME": 0, "RESET": 0}
        self._log_buffer = []

        self._inicializar_parametros()

    # -------------------------------------------------------------------------
    # Capa de abstracción de E/S (Simulación vs Robot Real)
    # -------------------------------------------------------------------------
    def es_simulacion(self) -> bool:
        return self.rdk.RunMode() == RUNMODE_SIMULATE

    def leer_di(self, nombre: str) -> int:
        if self.es_simulacion():
            return a_bit(self.rdk.getParam(f"DI_{nombre}"))
        return a_bit(self.robot.getDI(ENTRADAS[nombre]))

    def escribir_do(self, nombre: str, valor: int) -> None:
        bit = 1 if valor else 0
        self.robot.setDO(SALIDAS[nombre], bit)
        if self.es_simulacion():
            self.rdk.setParam(f"DO_{nombre}", bit)

    # -------------------------------------------------------------------------
    # Comunicación con el HMI (estado, log, progreso, parámetro d)
    # -------------------------------------------------------------------------
    def _inicializar_parametros(self) -> None:
        if self.es_simulacion():
            for nombre in ENTRADAS:
                if self.rdk.getParam(f"DI_{nombre}") in (None, ""):
                    self.rdk.setParam(f"DI_{nombre}", 0)

        self.rdk.setParam(PARAM_D, self.d)
        self.rdk.setParam(PARAM_SALIR, 0)
        self.rdk.setParam(PARAM_PROGRESO, 0)

        self.escribir_do("IDLE", 1)
        self.escribir_do("READY", 1)
        self.escribir_do("RUN", 0)
        self.escribir_do("WAIT", 0)
        self.escribir_do("FAULT", 0)
        self.escribir_do("DONE", 0)

        self.actualizar_estado("Listo")
        self.registrar_evento("Sistema inicializado y listo.")

    def actualizar_estado(self, texto: str) -> None:
        self.rdk.setParam(PARAM_ESTADO, texto)

    def actualizar_progreso(self, porcentaje: int) -> None:
        valor = max(0, min(100, int(porcentaje)))
        self.rdk.setParam(PARAM_PROGRESO, valor)

    def registrar_evento(self, mensaje: str) -> None:
        hora = datetime.now().strftime("%H:%M:%S")
        linea = f"[{hora}] {mensaje}"
        print(linea)
        self._log_buffer.append(linea)
        if len(self._log_buffer) > MAX_LINEAS_LOG:
            self._log_buffer = self._log_buffer[-MAX_LINEAS_LOG:]
        self.rdk.setParam(PARAM_LOG, "\n".join(self._log_buffer))

    def leer_d_actual(self) -> float:
        """Lee 'd' desde el parámetro de estación si el HMI lo modificó."""
        raw = self.rdk.getParam(PARAM_D)
        try:
            if raw not in (None, ""):
                self.d = float(str(raw).strip())
        except ValueError:
            pass
        return self.d

    # -------------------------------------------------------------------------
    # Vigilancia de STOP y primitivas de movimiento
    # -------------------------------------------------------------------------
    def check_stop(self) -> None:
        if self.leer_di("STOP"):
            self.robot.Stop()
            raise ParoSolicitado()

    def pausa_vigilada(self, segundos: float) -> None:
        """Espera revisando STOP periódicamente para no perder respuesta."""
        self.check_stop()
        if not self.es_simulacion() or not STOP_EN_MOVIMIENTO:
            self.robot.Pause(int(segundos * 1000))
            self.check_stop()
            return

        pasos = max(1, int(segundos / 0.02))
        for _ in range(pasos):
            self.check_stop()
            pause(0.02)

    def esperar_fin(self) -> None:
        while self.robot.Busy():
            self.check_stop()
            pause(0.02)

    def mover_j(self, destino) -> None:
        self.check_stop()
        if STOP_EN_MOVIMIENTO:
            self.robot.MoveJ(destino, blocking=False)
            self.esperar_fin()
        else:
            self.robot.MoveJ(destino, blocking=True)
            self.check_stop()

    def mover_l(self, destino) -> None:
        self.check_stop()
        if STOP_EN_MOVIMIENTO:
            self.robot.MoveL(destino, blocking=False)
            self.esperar_fin()
        else:
            self.robot.MoveL(destino, blocking=True)
            self.check_stop()

    def mover_tool_z(self, dz: float) -> None:
        """Desplazamiento lineal sobre el eje Z de la herramienta activa."""
        self.mover_l(self.robot.Pose() * transl(0, 0, dz))

    def agarrar(self) -> None:
        self.escribir_do("WAIT", 1)
        self.pausa_vigilada(0.5)
        self.tool.AttachClosest()
        self.escribir_do("WAIT", 0)

    def soltar(self) -> None:
        self.escribir_do("WAIT", 1)
        self.pausa_vigilada(0.5)
        self.tool.DetachAll(self.frame)
        self.escribir_do("WAIT", 0)

    def levantar(self) -> None:
        self.mover_tool_z(Z_LEVANTAR)

    def encajar(self) -> None:
        z_encaje = 200.0 + self.leer_d_actual()
        self.mover_tool_z(z_encaje)

    # -------------------------------------------------------------------------
    # Secuencia compartida y rutinas
    # -------------------------------------------------------------------------
    def colocar_pieza(self, destino, paso_ini: int = 0, paso_fin: int = 100) -> None:
        """
        Secuencia base conservada del programa original:
        Home -> Target 2 -> bajar 50 mm -> agarrar -> subir 50 mm -> levantar 200 mm
        -> Home -> destino -> encajar (200 + d) mm -> soltar -> levantar 200 mm.
        """
        def prog(fraccion: float):
            self.actualizar_progreso(int(paso_ini + (paso_fin - paso_ini) * fraccion))

        self.mover_j(self.targets["home"])
        prog(0.10)
        self.mover_j(self.targets["agarre"])
        prog(0.20)
        self.mover_tool_z(Z_AGARRE)
        prog(0.30)
        self.agarrar()
        prog(0.40)
        self.mover_tool_z(-Z_AGARRE)
        prog(0.50)
        self.levantar()
        prog(0.60)
        self.mover_j(self.targets["home"])
        prog(0.70)
        self.mover_j(destino)
        prog(0.80)
        self.encajar()
        prog(0.88)
        self.soltar()
        prog(0.94)
        self.levantar()
        prog(1.00)

    def correr_rutina(self, n: int) -> None:
        match n:
            case 1:  # T y dos tubos
                self.colocar_pieza(self.targets["izq"], 0, 48)
                self.colocar_pieza(self.targets["der"], 48, 95)
                self.mover_j(self.targets["home"])
                self.actualizar_progreso(100)

            case 2:  # Unión por arriba
                #self.colocar_pieza(self.targets["izq"], 0, 48)
                #self.colocar_pieza(self.targets["der"], 48, 95)
                # Si luego quieres usar Target arriba como en tu borrador:
                self.colocar_pieza(self.targets["arriba"], 0, 95)
                self.mover_j(self.targets["home"])
                self.actualizar_progreso(100)

            case 3:  # Codo con ajuste a la izquierda
                self.colocar_pieza(self.targets["izq"], 0, 95)
                self.mover_j(self.targets["home"])
                self.actualizar_progreso(100)

    def ejecutar_accion(self, descripcion: str, accion, *args) -> bool:
        """
        Ejecuta una acción gestionando IDLE/READY/RUN/FAULT.
        Devuelve True si finalizó normal, False si STOP la interrumpió.
        """
        self.escribir_do("IDLE", 0)
        self.escribir_do("READY", 0)
        self.escribir_do("WAIT", 0)
        self.escribir_do("RUN", 1)
        self.actualizar_estado(descripcion)

        try:
            accion(*args)
        except ParoSolicitado:
            self._activar_paro("STOP activado durante la ejecución.")
            return False

        self.escribir_do("RUN", 0)
        if self.paro_activo:
            # Ejemplo: terminó HOME de recuperación, pero sigue pendiente RESET
            self.escribir_do("IDLE", 0)
            self.escribir_do("READY", 0)
            self.escribir_do("FAULT", 1)
            self.escribir_do("WAIT", 1)
            self.actualizar_estado("Paro de emergencia - requiere RESET")
        else:
            self.escribir_do("IDLE", 1)
            self.escribir_do("READY", 1)
        return True

    def _activar_paro(self, motivo: str) -> None:
        self.paro_activo = True
        self.robot.Stop()
        self.escribir_do("RUN", 0)
        self.escribir_do("READY", 0)
        self.escribir_do("IDLE", 0)
        self.escribir_do("FAULT", 1)
        self.escribir_do("WAIT", 1)
        self.actualizar_estado("Paro de emergencia - requiere RESET")
        self.registrar_evento(motivo)

    # -------------------------------------------------------------------------
    # Ciclo de escaneo (un paso del bucle principal)
    # -------------------------------------------------------------------------
    def paso_ciclo(self) -> bool:
        """
        Ejecuta una iteración de la lógica de control.
        Devuelve False si el HMI solicitó terminar el programa.
        """
        if a_bit(self.rdk.getParam(PARAM_SALIR)):
            self.robot.Stop()
            self.escribir_do("RUN", 0)
            self.escribir_do("READY", 0)
            self.escribir_do("IDLE", 1)
            self.actualizar_estado("Programa detenido")
            self.registrar_evento("Cierre solicitado desde el HMI.")
            return False

        stop = self.leer_di("STOP")
        ahora = {n: self.leer_di(n) for n in ("START", "HOME", "RESET")}
        flanco = {n: (ahora[n] == 1 and self.ant[n] == 0) for n in ahora}
        self.ant = ahora

        # 1) STOP tiene máxima prioridad mientras esté activo
        if stop:
            if not self.paro_activo:
                self._activar_paro("STOP activado en reposo.")
            return True

        # 2) RESET libera el enclavamiento de paro y limpia DONE
        if flanco["RESET"]:
            self.paro_activo = False
            self.escribir_do("DONE", 0)
            self.escribir_do("FAULT", 0)
            self.escribir_do("WAIT", 0)
            self.escribir_do("IDLE", 1)
            self.escribir_do("READY", 1)
            self.actualizar_progreso(0)
            self.actualizar_estado("Listo")
            self.registrar_evento("RESET aplicado. Sistema listo.")

        # 3) HOME permitido incluso tras STOP (una vez liberado el botón STOP)
        elif flanco["HOME"]:
            self.registrar_evento("HOME solicitado.")
            if self.ejecutar_accion("Yendo a Home...", self.mover_j, self.targets["home"]):
                if not self.paro_activo:
                    self.actualizar_estado("Listo")
                self.registrar_evento("Robot en posición Home.")

        # 4) START por flanco
        elif flanco["START"]:
            if self.paro_activo:
                self.registrar_evento("START ignorado: requiere RESET tras STOP.")
                return True

            r1 = self.leer_di("R1")
            r2 = self.leer_di("R2")
            rutina = r1 | (r2 << 1)

            if rutina == 0:
                self.registrar_evento("START ignorado: ninguna rutina seleccionada (R1=0, R2=0).")
                return True

            nombre_rut = NOMBRES_RUTINAS.get(rutina, f"Rutina {rutina}")
            self.escribir_do("DONE", 0)
            self.actualizar_progreso(0)
            self.registrar_evento(f"START -> Iniciando rutina {rutina}: {nombre_rut} (d={self.leer_d_actual():.1f} mm).")

            ok = self.ejecutar_accion(
                f"Ejecutando rutina {rutina}: {nombre_rut}",
                self.correr_rutina,
                rutina,
            )
            if ok:
                self.escribir_do("DONE", 1)
                self.actualizar_estado("Terminado")
                self.registrar_evento(f"Rutina {rutina} ({nombre_rut}) terminada.")

        return True

    def ejecutar_bucle(self) -> None:
        try:
            while self.paso_ciclo():
                pause(0.05)
        except KeyboardInterrupt:
            self.robot.Stop()
            self.registrar_evento("Programa interrumpido manualmente (Ctrl+C).")


# =============================================================================
# 4) INICIALIZACIÓN EN ROBODK
# =============================================================================
def main():
    rdk = Robolink()

    # Selección de robot (si solo hay uno, puedes cambiar a RDK.Item("", ITEM_TYPE_ROBOT))
    robot = rdk.ItemUserPick("Selecciona el robot (Yaskawa Motoman MH6)", ITEM_TYPE_ROBOT)
    if not robot.Valid():
        raise RuntimeError("No se seleccionó un robot válido.")

    frame = rdk.Item(NOMBRE_FRAME, ITEM_TYPE_FRAME)
    if not frame.Valid():
        raise RuntimeError(f"No se encontró el frame '{NOMBRE_FRAME}'.")

    # Buscar el frame "Pieza" como hijo directo de "Mesa"
    frame_pieza = None
    for hijo in frame.Childs():
        if hijo.Type() == ITEM_TYPE_FRAME and hijo.Name() == NOMBRE_FRAME_PIEZA:
            frame_pieza = hijo
            break
    if frame_pieza is None:
        raise RuntimeError(
            f"No se encontró el frame '{NOMBRE_FRAME_PIEZA}' como hijo de '{NOMBRE_FRAME}'."
        )

    # Targets de "Mesa" (evita agarrar el "Target 2" que está dentro de "Pieza")
    # Targets de destino buscados dentro de "Pieza"
    targets = {
        "home":   get_target_en_frame(frame, "Home"),
        "agarre": get_target_en_frame(frame, "Target 2"),
        "izq":    get_target_en_frame(frame_pieza, "Target izq"),
        "arriba": get_target_en_frame(frame_pieza, "Target arriba"),
        "der":    get_target_en_frame(frame_pieza, "Target der"),
    }

    # Herramienta "Ventosas" (con respaldo a la herramienta vinculada al robot)
    tool = rdk.Item(NOMBRE_TOOL, ITEM_TYPE_TOOL)
    if not tool.Valid():
        tool = robot.getLink(ITEM_TYPE_TOOL)
    if not tool.Valid():
        raise RuntimeError(f"No se encontró la herramienta '{NOMBRE_TOOL}' ni una herramienta activa.")

    robot.setPoseFrame(frame)
    robot.setPoseTool(tool)
    robot.setSpeed(VELOCIDAD_MM_S)
    robot.setRounding(ROUNDING_MM)

    controlador = ControladorPickAndPlace(rdk, robot, frame, tool, targets)
    controlador.ejecutar_bucle()


if __name__ == "__main__":
    main()
