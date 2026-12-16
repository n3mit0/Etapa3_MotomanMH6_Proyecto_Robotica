<div align="center">
<picture>
    <source srcset="https://imgur.com/5bYAzsb.png" media="(prefers-color-scheme: dark)">
    <source srcset="https://imgur.com/Os03JoE.png" media="(prefers-color-scheme: light)">
    <img src="https://imgur.com/Os03JoE.png" alt="Escudo UNAL" width="350px">
</picture>

<h3>Curso de Robótica Industrial 2026-II · LabSIR</h3>

<h1>Clasificación y Ensamblaje Colaborativo de Tuberías de PVC</h1>

<h2>Profesores: <br>Pedro Fabián Cárdenas Herrera <br> Manuel Felipe Carranza Montenegro</h2>

<h4>Diego Barragan <br>
    Julieth Rojas <br>
    Issac Jordan <br>
    Felipe Vargas
</h4>

<p>
  <img alt="Yaskawa" src="https://img.shields.io/badge/Yaskawa-Motoman%20MH6-FFE500?logo=Yaskawa&logoColor=black">
</p>
</div>

---

## Descripción

Este repositorio documenta el proyecto de la línea de producción automatizada del laboratorio **LabSIR** (Universidad Nacional de Colombia), conformada por **cuatro estaciones interdependientes** que clasifican, orientan, ensamblan (sin adhesivos) y verifican accesorios y tubería de **PVC de 1/2"** según una receta.

La línea opera en dos modos:

- **Modo C (Clasificación y distribución):** identifica, orienta, transfiere y clasifica las piezas sin inserción.
- **Modo E (Clasificación y ensamblaje):** clasifica, orienta, ensambla por presión controlada y verifica el subconjunto.

| Etapa | Robot industrial | Robot auxiliar | Software | Función |
| :---: | :--- | :--- | :--- | :--- |
| 1 | ABB IRB 140 "Caín" | PhantomX Pincher P1 | RobotStudio (RAPID) | Identificación, preseparación y clasificación |
| 2 | Epson T3 401S "Junior" | PhantomX Pincher P2 | EPSON RC+ (SPEL+) | Selección, orientación y alimentación del útil |
| 3 | Yaskawa Motoman MH6 "El Chambeador" | PhantomX Pincher P3 *(no integrado)* | RoboDK (Python) | Sujeción guiada e inserción controlada |
| 4 | ABB IRB 140 "Abel" | PhantomX Pincher P4 | RobotStudio (RAPID) | Inspección, aceptación y distribución final |

---

## Objetivos del repositorio

- Organizar el desarrollo del proyecto de la línea de producción por estaciones.
- Documentar procedimientos, código, simulaciones, pruebas y evidencias.
- Presentar formalmente a los integrantes del equipo y su aporte.
- Mantener una estructura clara y ordenada para la evaluación.

---

## Integrantes del equipo

### Diego A. Barragan M.

- **Nombre completo:** Diego A. Barragan M.
- **Carrera:** Ingeniería Mecatrónica
- **Correo institucional:** dbarraganm@unal.edu.co
- **Usuario de GitHub:** [Chopsueyb](https://github.com/Chopsueyb)
- **Rol en el equipo:** Documentación, modelado y control de robots
- **Intereses:** Robótica autónoma, móvil y agrícola
- **Descripción breve:**  
  Estudiante de octavo semestre de Ingeniería Mecatrónica de la Universidad Nacional de Colombia.

---

### Julieth M. Rojas C.

- **Nombre completo:** Julieth M. Rojas C.
- **Carrera:** Ingeniería Mecatrónica
- **Correo institucional:** julrojasc@unal.edu.co
- **Usuario de GitHub:** [n3mit0](https://github.com/n3mit0)
- **Rol en el equipo:** Programación, simulación y control de robots
- **Intereses:** Robótica autónoma, móvil y agrícola
- **Descripción breve:**  
  Estudiante de octavo semestre de Ingeniería Mecatrónica de la Universidad Nacional de Colombia.

---

## Estructura del repositorio

```text
proyecto_linea_pvc_labsir/
├── README.md
├── responsables.md                              # Matriz de responsabilidades y bitácora del equipo
├── 01_arquitectura_global/                      # Documento técnico global, distribución en planta, seguridad y protocolos
├── 02_estacion_clasificacion_ABB_Pincher/       # Etapa 1: ABB IRB 140 "Caín" + Pincher P1 (RobotStudio / RAPID)
├── 03_estacion_orientacion_Epson_Pincher/       # Etapa 2: Epson T3 401S "Junior" + Pincher P2 (EPSON RC+ / SPEL+)
├── 04_estacion_ensamble_Motoman_Pincher/        # Etapa 3: Yaskawa Motoman MH6 "El Chambeador" + Pincher P3 (RoboDK / Python)
│   └── proyecto_v2.py                           # Programa principal de control del Motoman MH6
├── 05_estacion_verificacion_ABB_Pincher/        # Etapa 4: ABB IRB 140 "Abel" + Pincher P4 (RobotStudio / RAPID)
├── 06_vision_artificial/                        # Dataset, calibración, algoritmo de clasificación e inspección
├── 07_hmi_integracion/                          # HMI común de línea, HMI local Estación 3 y protocolo de coordinación
│   └── panel_grap_hmi.py                        # Interfaz gráfica en tkinter conectada a RoboDK (Estación 3)
├── 08_simulaciones_cad/                         # Estaciones virtuales (RobotStudio, RoboDK, EPSON RC+), CAD y planos
│   ├── robodk/
│   │   └── proyecto.rdk                         # [POR COMPLETAR: archivo de estación RoboDK]
│   ├── cad/                                     # Modelos CAD (STEP/SLDPRT/STL) de grippers y soportes (fixtures)
│   │   ├── soporte_1_vertical_compacto.step     # [POR COMPLETAR: archivo CAD Modelo 1]
│   │   ├── soporte_2_vertical_panal.step        # [POR COMPLETAR: archivo CAD Modelo 2]
│   │   └── soporte_3_horizontal_cuna.step       # [POR COMPLETAR: archivo CAD Modelo 3]
│   ├── planos/                                  # [POR COMPLETAR: planos acotados en PDF]
│   └── fotos/                                   # Fotos de los soportes impresos en 3D y montaje real
│       ├── resultado_soporte_1.jpeg             # Resultado físico Modelo 1 (soporte vertical compacto)
│       ├── resultado_soporte_2.jpeg             # Resultado físico Modelo 2 (soporte vertical con placa panal)
│       └── resultado_soporte_3.jpeg             # Resultado físico Modelo 3 (soporte horizontal tipo cuna)
├── 09_pruebas_resultados/                       # Matriz de pruebas, tiempos de ciclo, métricas y comparación manual vs. auto
│   └── matriz_pruebas.md
└── 10_videos_evidencias/                        # Capturas HMI/simulaciones y enlace al vídeo final
    └── img/
        ├── hmi.png
        ├── frames.png
        └── robodk_frames_targets.png            # [POR COMPLETAR: árbol de frames y targets]
```

---

## 1. Arquitectura global (`01_arquitectura_global/`)

### 1.1 Modos de operación y recetas de la línea

La línea admite dos modos de funcionamiento sobre accesorios comerciales de **PVC de 1/2"** (tubos rectos, uniones, codos de 90° y tees), con uniones desmontables sin adhesivos:
- **Modo C (Clasificación y distribución):** identifica, orienta, transfiere y clasifica las piezas sin inserción.
- **Modo E (Clasificación y ensamblaje):** clasifica, orienta, ensambla por presión controlada y verifica el subconjunto según receta.

| Código | Resultado | Criterio de finalización |
| :---: | :--- | :--- |
| `C0` | Lote de accesorios clasificados | Codos, uniones, tees y tubos identificados, orientados y distribuidos en sus contenedores con conteo registrado. |
| `E1` | Ensamble lineal | Dos tramos cortos de tubo montados en extremos opuestos de una unión recta. |
| `E2` | Ensamble en L | Dos tramos montados en un codo con la orientación especificada por la receta. |
| `E3` | Ensamble en T | Dos o tres tramos montados en una conexión T, según el útil definido. |

### 1.2 Asignación de robots y flujo completo de la línea

| Etapa | Robot industrial | Robot auxiliar | Software | Función conjunta |
| :---: | :--- | :--- | :--- | :--- |
| 1 | ABB IRB 140 `"Caín"` | Pincher X100 - P1 | RobotStudio (RAPID) | Identificación, preseparación y clasificación de accesorios. |
| 2 | Epson T3 401S `"Junior"` | Pincher X100 - P2 | EPSON RC+ (SPEL+) | Selección, orientación y alimentación del útil de preparación. |
| 3 | Yaskawa Motoman MH6 `"El Chambeador"` | Pincher X100 - P3 *(no integrado)* | RoboDK (Python) | Sujeción guiada por útil e inserción controlada de componentes. |
| 4 | ABB IRB 140 `"Abel"` | Pincher X100 - P4 | RobotStudio (RAPID) | Inspección, decisión de aceptación y distribución final. |

```mermaid
flowchart LR
    E1["Estación 1: ABB Caín + P1<br/>Clasificación por visión<br/>[POR COMPLETAR]"] --> E2["Estación 2: Epson Junior + P2<br/>Orientación por receta<br/>[POR COMPLETAR]"]
    E2 --> E3["Estación 3: Yaskawa Motoman MH6<br/>Ensamble con ventosas (sin Pincher P3)<br/>[Implementado en RoboDK]"]
    E3 --> E4["Estación 4: ABB Abel + P4<br/>Inspección y entrega<br/>[POR COMPLETAR]"]
```

### 1.3 Distribución en planta y seguridad de la línea

- **Distribución en planta:** `[POR COMPLETAR: insertar plano/esquema de la celda LabSIR, dimensiones de mesas, zonas de intercambio y mecanismo de transferencia física entre estaciones]`.
- **Evaluación de riesgos y permisos:** `[POR COMPLETAR: evaluación de riesgos, resguardos, cortinas/interbloqueos y procedimiento de puesta en marcha, parada y recuperación en LabSIR]`.

> **ADVERTENCIA CRÍTICA DE SEGURIDAD:**
> 1. La expresión *"ensamblaje colaborativo"* **no** implica certificación de robot colaborativo ni operación segura por contacto humano. Debe garantizarse exclusión mutua o separación de movimientos en zonas compartidas.
> 2. El botón **STOP** por software en el HMI (`panel_grap_hmi.py`) y la señal `DI_STOP` en Python **NO reemplazan el paro de emergencia físico (E-Stop cableado)** del controlador del robot.
> 3. En operación real (LabSIR): ejecutar primeras pruebas en modo **TEACH** a velocidad reducida (`<= 250 mm/s`) con hombre muerto (*deadman switch*) activo y supervisión docente.

---

## 2. Estación 1 — Clasificación (`02_estacion_clasificacion_ABB_Pincher/`)

- **Equipos:** ABB IRB 140 `"Caín"` + PhantomX Pincher X100 (`P1`).
- **Software y lenguaje:** RobotStudio (`RAPID`) + control de Pincher `[POR COMPLETAR]`.
- **Secuencia y calibración:** `[POR COMPLETAR: frames, trayectorias, interacción con visión artificial y manejo de fallas]`.
- **Archivos de código:** `[POR COMPLETAR: listar archivos .mod / scripts de P1]`.

---

## 3. Estación 2 — Orientación (`03_estacion_orientacion_Epson_Pincher/`)

- **Equipos:** Epson T3 401S `"Junior"` + PhantomX Pincher X100 (`P2`).
- **Software y lenguaje:** EPSON RC+ (`SPEL+`) + control de Pincher `[POR COMPLETAR]`.
- **Secuencia y fixture de orientación:** `[POR COMPLETAR: preparación de kits por receta, señal KIT_LISTO y manejo de fallas]`.
- **Archivos de código:** `[POR COMPLETAR: listar archivos .prg / scripts de P2]`.

---

## 4. Estación 3 — Ensamble (`04_estacion_ensamble_Motoman_Pincher/`)

**Archivos en el repositorio:** `04_estacion_ensamble_Motoman_Pincher/proyecto_v2.py`.

### 4.1 Equipos y alcance implementado

- **Robot principal:** Yaskawa Motoman MH6 `"El Chambeador"` (simulado en RoboDK).
- **Controlador físico (despliegue real):** `[POR COMPLETAR: modelo exacto de controlador Yaskawa en LabSIR, ej. DX100/FS100]`.
- **Robot auxiliar previsto:** PhantomX Pincher X100 (`P3`) *(no integrado por falta de comunicación con el equipo responsable; puesto de pieza asumido fijo en el fixture)*.
- **Herramienta (efector final):** Gripper de ventosas identificado en RoboDK como `Ventosas` (`tool.AttachClosest()` para agarre y `tool.DetachAll(frame)` para liberación).
- **Software:** RoboDK, Python 3.10+ (`robodk`, `tkinter`).

### 4.2 Rutinas implementadas en `proyecto_v2.py`

La estación ejecuta la toma (*pick*) de piezas desde un punto fijo y su inserción/encaje (*place*) sobre la pieza base según la combinación binaria de `R2 R1`:

| Código (`R2 R1`) | Valor `rutina = R1 \| (R2 << 1)` | Nombre en código (`NOMBRES_RUTINAS`) | Receta global asociada | Comportamiento **real** en `proyecto_v2.py` |
| :---: | :---: | :--- | :---: | :--- |
| `0 0` | `0` | Ninguna | — | `START` se ignora y se registra aviso en el log. |
| `0 1` | `1` | T y dos tubos | `E3` | Coloca pieza en `Target izq`, luego en `Target der` y regresa a `Home`. |
| `1 0` | `2` | Unión | `E1` | Coloca pieza en `Target arriba` y regresa a `Home` *(las líneas de `izq`/`der` están comentadas en el código)*. |
| `1 1` | `3` | Codo con ajuste a la izquierda | `E2` | Coloca pieza en `Target izq` y regresa a `Home`. |

### 4.3 Sistemas de referencia (Frames y Targets) y parámetros

![Frames de la Estación 3](Images/frames.png)

Para evitar ambigüedad (existe otro `Target 2` dentro de `Pieza`), el programa busca cada target **únicamente entre los hijos directos** de su frame padre:

| Frame padre | Ítem | Tipo | Función en la estación |
| :--- | :--- | :--- | :--- |
| Estación | `Mesa` | Frame | Marco de referencia principal (`robot.setPoseFrame(frame)`). |
| `Mesa` | `Home` | Target | Posición segura de reposo y tránsito entre operaciones. |
| `Mesa` | `Target 2` | Target | Punto de aproximación para agarre de material. |
| `Mesa` | `Pieza` | Frame | Sub-frame hijo directo de `Mesa` con los destinos de ensamble. |
| `Pieza` | `Target izq` | Target | Destino de encaje izquierdo (rutinas 1 y 3). |
| `Pieza` | `Target der` | Target | Destino de encaje derecho (rutina 1). |
| `Pieza` | `Target arriba` | Target | Destino de encaje superior (rutina 2). |

**Parámetros de movimiento (`proyecto_v2.py`):**
- Desplazamientos relativos sobre el **eje Z de la herramienta (`Ventosas`)**:
  - Bajada para agarre: `Z_AGARRE = +50.0 mm` (y subida `-50.0 mm`).
  - Levantamiento/retirada: `Z_LEVANTAR = -200.0 mm`.
  - Encaje: `200.0 + d` mm, con `D_INICIAL = 18.0 mm` (modificable en vivo desde el HMI mediante `HMI_D`).
- Velocidad lineal: `300 mm/s` | Blending/rounding: `5 mm`.
- Vigilancia de paro en movimiento: `STOP_EN_MOVIMIENTO = True` (usa movimientos no bloqueantes `blocking=False` + `robot.Busy()` + `robot.Stop()`).

### 4.4 Arquitectura y simulación de E/S (Simulación vs. Robot real)

El código selecciona automáticamente el modo mediante `RDK.RunMode() == RUNMODE_SIMULATE`:
- **En simulación:** `leer_di()` lee `RDK.getParam("DI_<nombre>")`; `escribir_do()` escribe `robot.setDO()` y `RDK.setParam("DO_<nombre>", bit)`.
- **En robot real:** usa directamente `robot.getDI()` y `robot.setDO()`.
- **Conversión segura (`a_bit`):** convierte texto (`""`, `"0"`, `"1"`, `"1.0"`) a número antes de evaluar, evitando que `"0"` se evalúe como verdadero en Python.

```mermaid
flowchart LR
    subgraph PC["PC de Operación / Simulación"]
        HMI["HMI externo<br/>07_hmi_integracion/panel_grap_hmi.py"]
        PARAMS["Parámetros de estación RoboDK<br/>DI_* / DO_* / HMI_*"]
        PROG["Programa principal<br/>04_estacion_ensamble_Motoman_Pincher/proyecto_v2.py"]
        RDK["RoboDK<br/>(RUNMODE_SIMULATE)"]
    end

    subgraph SIM["Entorno Simulado"]
        ROB_SIM["Yaskawa Motoman MH6<br/>+ Tool Ventosas"]
    end

    subgraph REAL["Entorno Real (RUNMODE != SIMULATE)"]
        CTRL["Controlador Yaskawa<br/>E/S físicas (getDI / setDO)"]
        ROB_REAL["Robot Motoman MH6 Real"]
    end

    HMI -- "Escribe DI_*, HMI_D, HMI_SALIR" --> PARAMS
    PARAMS -- "Lee DO_*, HMI_ESTADO, HMI_LOG, HMI_PROGRESO" --> HMI
    PROG <--> PARAMS
    PROG --> RDK
    RDK --> ROB_SIM
    PROG -. "Modo real (automático por RunMode)" .-> CTRL
    CTRL -.-> ROB_REAL
```

| Señal | Tipo | N.º controlador (ejemplo) | Parámetro simulación | Comportamiento | Descripción |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `START` | Entrada | 1 | `DI_START` | Flanco (`0→1`) | Inicia rutina seleccionada si el robot está parado y sin paro activo. |
| `STOP` | Entrada | 2 | `DI_STOP` | Nivel (interrupción) | Frena el robot (`robot.Stop()`), corta rutina y enclava `paro_activo`. |
| `RESET` | Entrada | 3 | `DI_RESET` | Flanco (`0→1`) | Libera enclavamiento de `STOP` (tras soltarlo) y limpia `DONE`/`FAULT`. |
| `HOME` | Entrada | 4 | `DI_HOME` | Flanco (`0→1`) | Lleva el robot a `Home` (permitido tras `STOP` para recuperación). |
| `R1` | Entrada | 5 | `DI_R1` | Nivel (bit 0) | Selección de rutina (bit menos significativo). |
| `R2` | Entrada | 6 | `DI_R2` | Nivel (bit 1) | Selección de rutina (bit más significativo). |
| `IDLE` | Salida | 1 | `DO_IDLE` | Nivel | Estación inicializada, sin orden activa. |
| `READY` | Salida | 2 | `DO_READY` | Nivel | Preparada para recibir `START`. |
| `RUN` | Salida | 3 | `DO_RUN` | Nivel | Ejecutando receta o movimiento `HOME`. |
| `WAIT` | Salida | 4 | `DO_WAIT` | Nivel | Pausa de agarre/soltar (`0.5 s`) o espera de `RESET` tras `STOP`. |
| `FAULT` | Salida | 5 | `DO_FAULT` | Nivel | Paro de emergencia activo / requiere `RESET`. |
| `DONE` | Salida | 6 | `DO_DONE` | Nivel | Rutina terminada correctamente. |

### 4.5 Diagramas de flujo y manejo de fallas (Implementado)

#### Flujo del programa principal (`proyecto_v2.py`)
```mermaid
flowchart TD
    INI(["Inicio: inicializar E/S y parámetros"]) --> LOOP{"¿HMI_SALIR == 1?"}
    LOOP -- Sí --> FIN(["Detener robot y terminar"])
    LOOP -- No --> LEER["Leer STOP, START, HOME, RESET y detectar flancos"]
    LEER --> CHK_STOP{"¿STOP == 1?"}
    CHK_STOP -- Sí --> PARO["robot.Stop, paro_activo=True<br/>RUN=0, READY=0, IDLE=0, FAULT=1, WAIT=1"]
    PARO --> PAUSA["pause 0.05s"] --> LOOP
    CHK_STOP -- No --> CHK_RST{"¿Flanco RESET?"}
    CHK_RST -- Sí --> RST["paro_activo=False<br/>DONE=0, FAULT=0, WAIT=0, IDLE=1, READY=1"] --> PAUSA
    CHK_RST -- No --> CHK_HOME{"¿Flanco HOME?"}
    CHK_HOME -- Sí --> EJ_HOME["Ejecutar MoveJ Home<br/>vigilando STOP"] --> PAUSA
    CHK_HOME -- No --> CHK_START{"¿Flanco START?"}
    CHK_START -- No --> PAUSA
    CHK_START -- Sí --> CHK_P{"¿paro_activo?"}
    CHK_P -- Sí --> IGN_P["Ignorar y registrar aviso: requiere RESET"] --> PAUSA
    CHK_P -- No --> RUT["Leer rutina = R1 | (R2 << 1)"]
    RUT --> CHK_R{"¿rutina == 0?"}
    CHK_R -- Sí --> IGN_R["Ignorar y registrar aviso"] --> PAUSA
    CHK_R -- No --> EJ_RUT["DONE=0, RUN=1, READY=0<br/>Ejecutar rutina vigilando STOP"]
    EJ_RUT --> OK{"¿Terminó sin STOP?"}
    OK -- Sí --> DONE["DONE=1, RUN=0, IDLE=1, READY=1<br/>Estado: Terminado"] --> PAUSA
    OK -- No --> PARO
```

#### Flujo de subrutina `colocar_pieza(destino)`
```mermaid
flowchart TD
    A(["Inicio colocar_pieza(destino)"]) --> B["MoveJ Home"]
    B --> C["MoveJ Target 2 (agarre)"]
    C --> D["MoveL Tool Z +50 mm"]
    D --> E["agarrar: WAIT=1, pausa 0.5s, AttachClosest, WAIT=0"]
    E --> F["MoveL Tool Z -50 mm"]
    F --> G["levantar: MoveL Tool Z -200 mm"]
    G --> H["MoveJ Home"]
    H --> I["MoveJ destino (izq / der / arriba)"]
    I --> J["encajar: MoveL Tool Z +(200 + d) mm"]
    J --> K["soltar: WAIT=1, pausa 0.5s, DetachAll(Mesa), WAIT=0"]
    K --> L["levantar: MoveL Tool Z -200 mm"]
    L --> M(["Fin colocar_pieza"])
```

#### Tratamiento de fallas ante `STOP`
```mermaid
flowchart TD
    MOV["Robot en movimiento MoveJ / MoveL<br/>blocking=False"] --> BUSY{"¿robot.Busy()?"}
    BUSY -- Sí --> CHK{"¿DI_STOP == 1?"}
    CHK -- No --> P["pause 0.02s"] --> BUSY
    CHK -- Sí --> EX["robot.Stop + raise ParoSolicitado"]
    EX --> ACT["paro_activo = True<br/>RUN=0, READY=0, IDLE=0, FAULT=1, WAIT=1<br/>Nota: NO ejecuta DetachAll -> vacío se mantiene"]
    ACT --> LIB["Operador libera botón STOP"]
    LIB --> REC{"¿Recuperación?"}
    REC -- HOME --> H["MoveJ Home<br/>Al terminar sigue FAULT=1 hasta RESET"] --> REC
    REC -- RESET --> RES["paro_activo=False, FAULT=0, WAIT=0<br/>IDLE=1, READY=1, DONE=0"]
    RES --> LISTO(["Listo para nuevo START"])
```

### 4.6 Instrucciones de ejecución (Estación 3)

**Requisitos:** Python 3.10+ (usa `match/case`), RoboDK instalado y paquete `robodk`.

1. Instalar la API de RoboDK:
   ```bash
   pip install robodk
   ```
2. Abrir la estación en RoboDK (`08_simulaciones_cad/robodk/[NOMBRE_ESTACION].rdk`).
3. Ejecutar el programa principal dentro de RoboDK o desde una primera terminal:
   ```bash
   python 04_estacion_ensamble_Motoman_Pincher/proyecto_v2.py
   ```
4. Seleccionar el robot **Yaskawa Motoman MH6** en el diálogo emergente.
5. En una segunda terminal, lanzar el HMI local:
   ```bash
   python 07_hmi_integracion/panel_grap_hmi.py
   ```
6. Al finalizar, pulsar **Terminar programa principal** en el HMI y cerrar la ventana.

---

## 5. Estación 4 — Verificación (`05_estacion_verificacion_ABB_Pincher/`)

- **Equipos:** ABB IRB 140 `"Abel"` + PhantomX Pincher X100 (`P4`).
- **Software y lenguaje:** RobotStudio (`RAPID`) + control de Pincher `[POR COMPLETAR]`.
- **Inspección y criterios de decisión (`APROBADO` / `RECHAZADO` / `REPROCESO`):** `[POR COMPLETAR]`.
- **Archivos de código:** `[POR COMPLETAR: listar archivos .mod / scripts de P4]`.

---

## 6. Visión artificial (`06_vision_artificial/`)

- **Cámara, iluminación y calibración imagen-estación:** `[POR COMPLETAR]`.
- **Algoritmo de detección, segmentación y clasificación (codo, unión, tee):** `[POR COMPLETAR]`.
- **Inspección final en Estación 4:** `[POR COMPLETAR]`.
- **Dataset, métricas de desempeño y ejemplos de aciertos/errores:** `[POR COMPLETAR]`.

---

## 7. HMI e integración (`07_hmi_integracion/`)

**Archivos en el repositorio:** `07_hmi_integracion/panel_grap_hmi.py`.

### 7.1 HMI común de la línea (Integración global)

- **Plataforma y pantallas globales (4 estaciones, contadores, alarmas y receta global):** `[POR COMPLETAR: documentar HMI común de línea cuando se integren las 4 estaciones]`.

### 7.2 Estados funcionales comunes (Requisitos Sección 6 vs. Implementación Estación 3)

| Estado del curso | Salida en código | Comportamiento actual en `proyecto_v2.py` | Correspondencia |
| :--- | :--- | :--- | :--- |
| `IDLE` | `DO_IDLE` | `1` al iniciar, al terminar sin paro, tras `RESET` y al cerrar. `0` durante movimiento o paro. | **Cumple**. |
| `READY` | `DO_READY` | `1` solo cuando el robot está parado y sin `paro_activo`. `0` durante `RUN` o tras `STOP`. | **Cumple**. |
| `RUN` | `DO_RUN` | `1` mientras ejecuta rutina o movimiento `HOME`. `0` al finalizar o ante `STOP`. | **Cumple**. |
| `WAIT` | `DO_WAIT` | `1` en pausas de `0.5 s` de `agarrar()`/`soltar()` y tras `STOP` esperando `RESET`. | **Parcial:** falta espera de transferencia/acuse externo. |
| `FAULT` | `DO_FAULT` | `1` al activar `STOP` (enclavado en `paro_activo = True`) hasta `RESET`. | **Aproximado:** no cubre fallas de vacío, colisión o timeout. |
| `DONE` | `DO_DONE` | `1` al completar rutina sin interrupciones; se limpia al iniciar otra rutina o con `RESET`. | **Cumple**. |

### 7.3 Diagrama de estados y protocolo de coordinación (DISEÑO OBJETIVO — Propuesto)

```mermaid
stateDiagram-v2
    [*] --> IDLE : Inicialización
    IDLE --> READY : Sistema verificado / sin paro
    READY --> WAIT : [Propuesto] Solicitud de pieza a Estación 2
    WAIT --> RUN : [Propuesto] Acuse pieza presente + zona libre
    READY --> RUN : START (flanco) con rutina != 0 [Implementado]
    RUN --> DONE : Rutina completada [Implementado]
    DONE --> WAIT : [Propuesto] Solicitud de entrega a Estación 4
    DONE --> READY : RESET o nuevo START [Implementado]
    READY --> FAULT : STOP activo [Implementado]
    RUN --> FAULT : STOP en movimiento [Implementado] / Falla [Propuesto]
    WAIT --> FAULT : STOP / Timeout [Propuesto]
    FAULT --> FAULT : HOME de recuperación (sin RESET) [Implementado]
    FAULT --> READY : STOP liberado + RESET [Implementado]
```

```mermaid
sequenceDiagram
    participant E2 as Estación 2 (Emisora)
    participant E3 as Estación 3 (Yaskawa MH6)
    participant E4 as Estación 4 (Receptora)

    Note over E2,E3: Recepción de pieza (Propuesto)
    E2->>E3: 1. Solicitud de entrega (REQ_IN = 1)
    E3->>E2: 2. Confirmación estación libre (READY_IN = 1)
    E2->>E3: 3. Transferencia de pieza
    E3->>E2: 4. Acuse de pieza presente (ACK_PIECE = 1)
    E2->>E3: 5. Liberación de zona (ZONE_CLEAR = 1)

    Note over E3: Ejecución de rutina (RUN=1 -> DONE=1)

    Note over E3,E4: Entrega de pieza (Propuesto)
    E3->>E4: 1. Solicitud de entrega (REQ_OUT = 1)
    E4->>E3: 2. Confirmación receptora libre (READY_NEXT = 1)
    E3->>E4: 3. Transferencia
    E4->>E3: 4. Acuse de pieza presente (ACK_NEXT = 1)
    E3->>E4: 5. Liberación de zona (ZONE_CLEAR_OUT = 1)
```

**Cambios mínimos pendientes en código para coordinación (Sección 6):**
1. Agregar en `proyecto_v2.py` las señales de entrada (`REQ_IN`, `ZONE_CLEAR_IN`, `READY_NEXT`, `ACK_NEXT`) y salida (`READY_IN`, `ACK_IN`, `REQ_OUT`, `ZONE_CLEAR_OUT`).
2. Implementar bandera booleana `transferencia_pendiente` para impedir una nueva transferencia sin `ACK_NEXT = 1`.
3. Reservar `DO_WAIT` para esperas de transferencia/agarre y desvincularlo de `DO_FAULT`.
4. Eliminar la definición duplicada de `_actualizar_rutina_label` en `panel_grap_hmi.py`.

### 7.4 HMI local implementado para Estación 3 (`panel_grap_hmi.py`)

Interfaz desarrollada en `tkinter` con widgets personalizados (`BarraProgresoRedondeada`, `BotonRedondeado`) y refresco cada `150 ms`:

![HMI local de la Estación 3](Images/hmi.png)

| Elemento en pantalla | Tipo | Señal / Parámetro | Función |
| :--- | :--- | :--- | :--- |
| Indicador superior | Texto grande | `HMI_ESTADO` | Estado actual (*Listo*, *Ejecutando rutina X*, *Paro de emergencia - requiere RESET*, *Terminado*, *Programa detenido*). |
| Barra de progreso | Barra (`0–100`) | `HMI_PROGRESO` | Porcentaje de avance de la rutina en curso. |
| `R1 (bit 0)` y `R2 (bit 1)` | Interruptores | `DI_R1`, `DI_R2` | Seleccionan la rutina (`0` a `3`) antes de dar `START`. |
| `Rutina seleccionada` | Texto | Calculado | Muestra número y nombre de la rutina elegida. |
| `STOP (PARO DE EMERGENCIA)` | Interruptor enclavado | `DI_STOP` | Queda activado al hacer clic (*STOP ACTIVO (clic para liberar)*); corta el movimiento. |
| `START` / `HOME` / `RESET` | Pulsadores (`400 ms`) | `DI_START`, `DI_HOME`, `DI_RESET` | Envían pulso de `1` durante `400 ms` para operar o recuperar el robot. |
| `Encaje d (mm)` + `Aplicar d` | Campo numérico + botón | `HMI_D` | Modifica en vivo la profundidad de encaje `d` (defecto `18.0 mm`). |
| LEDs `IDLE`..`DONE` | Indicadores LED (6) | `DO_IDLE`..`DO_DONE` | Estado en tiempo real de las 6 salidas digitales *(sin LED separado de VACIO)*. |
| Registro de Eventos | Texto con scroll | `HMI_LOG` | Historial con hora (`[HH:MM:SS]`, últimas 50 líneas). |
| `Terminar programa principal` | Botón con confirmación | `HMI_SALIR` | Detiene de forma ordenada el bucle de `proyecto_v2.py`. |

**Procedimiento de operación:**
1. **Normal:** verificar `IDLE` y `READY` encendidos → seleccionar `R1`/`R2` → ajustar `d` si aplica → pulsar `START` → esperar *Terminado* y LED `DONE`.
2. **Recuperación tras STOP:** clic en `STOP` (enciende `FAULT` y `WAIT`) → resolver causa → clic en `STOP` para liberar → *(opcional)* `HOME` → `RESET` (enciende `IDLE`/`READY`) → listo para `START`.

---

## 8. Simulaciones y diseño mecánico (`08_simulaciones_cad/`)

### 8.1 Simulación en RoboDK (Estación 3)

1. Cargar `08_simulaciones_cad/robodk/proyecto.rdk`.
2. Verificar en el árbol: robot **Yaskawa Motoman MH6**, herramienta `Ventosas`, frame `Mesa` (`Home`, `Target 2`, sub-frame `Pieza`) y targets hijos de `Pieza` (`Target izq`, `Target der`, `Target arriba`).
3. Confirmar modo **Simular** (clic derecho sobre `proyecto_v2` → *Ejecutar en el robot* desmarcado).

### 8.2 Simulaciones de otras estaciones y documentación mecánica

- **RobotStudio (Estaciones 1 y 4):** `[POR COMPLETAR: subir paquetes .rspag y guía de apertura]`.
- **EPSON RC+ (Estación 2):** `[POR COMPLETAR: subir proyecto de simulación y guía de apertura]`.
- **Planos técnicos (`08_simulaciones_cad/planos/`):** `[POR COMPLETAR: planos acotados en PDF]`.
- **Verificación dimensional y esfuerzos:** `[POR COMPLETAR: medición real de diámetros de PVC 1/2", tolerancias de encaje, validación de d = 18.0 mm, fuerza de succión de ventosas y justificación de inserción segura en fixture]`.

### 8.3 Modelos CAD de soportes (*fixtures*) para tubería y accesorios de PVC

Para garantizar la repetibilidad de posición y evitar desplazamientos durante la toma (*pick*) y el ensamble de la tubería de **PVC de 1/2"**, se diseñaron tres modelos CAD fabricados mediante impresión 3D (FDM). Cada soporte responde a una orientación de trabajo y estrategia de estabilidad distinta:

| Modelo | Nombre del soporte | Orientación de la pieza | Pieza objetivo | Características principales de diseño | Archivo CAD |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **1** | Soporte vertical compacto con anclaje | Vertical | Tubo PVC 1/2" | Base cuadrada compacta de bordes redondeados, collarín cilíndrico central y orificios pasantes para fijación a mesa. | `08_simulaciones_cad/cad/soporte_1_vertical_compacto.step` |
| **2** | Soporte vertical con placa estabilizadora tipo panal | Vertical | Tubo PVC 1/2" | Placa base rectangular amplia con aligeramiento hexagonal (panal de abeja), bordes modulares y collarín cilíndrico central. | `08_simulaciones_cad/cad/soporte_2_vertical_panal.step` |
| **3** | Soporte horizontal tipo cuna con placa estabilizadora | Horizontal | Unión recta / tubo PVC 1/2" | Placa base rectangular con entramado hexagonal y cuna central con paredes laterales guía que dejan libres ambos extremos. | `08_simulaciones_cad/cad/soporte_3_horizontal_cuna.step` |

#### Modelo 1 — Soporte vertical compacto con anclaje
- **Propósito:** Mantener un tramo de tubo de PVC de 1/2" en posición vertical ocupando la mínima huella posible en la mesa de trabajo.
- **Geometría CAD:** Base cuadrada con esquinas redondeadas, cavidad cilíndrica central con escalón de centrado para el diámetro exterior del tubo y orificios en las esquinas superiores para atornillado o fijación con pines sobre la superficie de la estación.
- **Vista CAD:** `[POR COMPLETAR: insertar render/captura CAD del Modelo 1]`

#### Modelo 2 — Soporte vertical con placa estabilizadora tipo panal
- **Propósito:** Sostener un tramo de tubo de PVC de 1/2" en posición vertical incrementando la estabilidad frente al vuelco sin depender obligatoriamente de tornillos de anclaje.
- **Geometría CAD:** Placa rectangular de gran área con patrón de vaciado hexagonal (*honeycomb*) orientado a reducir consumo de filamento y tiempo de impresión sin sacrificar rigidez en el plano. Incorpora muescas/bordes modulares en su perímetro y un collarín cilíndrico elevado en el centro para guiar el tubo.
- **Vista CAD:** `[POR COMPLETAR: insertar render/captura CAD del Modelo 2]`

#### Modelo 3 — Soporte horizontal tipo cuna con placa estabilizadora
- **Propósito:** Posicionar y retener una unión recta (o tramo corto de PVC de 1/2") en orientación horizontal, manteniendo alineado su eje y dejando despejadas sus bocas para operaciones de inserción axial.
- **Geometría CAD:** Comparte la arquitectura de placa base rectangular con entramado hexagonal y bordes modulares del Modelo 2, sustituyendo el collarín vertical por una cuna central con paredes laterales de contención que abrazan el contorno cilíndrico de la pieza.
- **Vista CAD:** `[POR COMPLETAR: insertar render/captura CAD del Modelo 3]`

---

## 9. Pruebas y resultados (`09_pruebas_resultados/`)

**Archivos en el repositorio:** `09_pruebas_resultados/matriz_pruebas.md`.

### 9.1 Matriz de pruebas — Estación 3 (Yaskawa Motoman MH6)

> **Estado:** todas las pruebas figuran como **Pendiente** hasta adjuntar evidencia de ejecución en RoboDK y/o laboratorio.

| ID | Descripción | Condición inicial | Entrada | Resultado esperado | Resultado obtenido | Estado | Evidencia |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| `PR-01` | `START` sin rutina | `IDLE=1`, `READY=1`, `R1=0`, `R2=0` | Pulso `START` (400 ms) | Robot no se mueve; aviso en log; `DONE=0`, `READY=1`. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-02` | Rutina 1 (T y dos tubos) | `READY=1`, `R1=1`, `R2=0` | Pulso `START` | Coloca pieza en `Target izq` y `Target der`, vuelve a `Home`, `DONE=1`. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-03` | Rutina 2 (Unión) | `READY=1`, `R1=0`, `R2=1` | Pulso `START` | Coloca pieza en `Target arriba`, vuelve a `Home`, `DONE=1`. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-04` | Rutina 3 (Codo izq.) | `READY=1`, `R1=1`, `R2=1` | Pulso `START` | Coloca pieza en `Target izq`, vuelve a `Home`, `DONE=1`. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-05` | `STOP` en movimiento | Rutina 1 en curso (`RUN=1`) | Activar `STOP` | Freno inmediato (`robot.Stop()`), `FAULT=1`, `WAIT=1`, pieza no se suelta. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-06` | `START` sin `RESET` | `STOP` liberado, `paro_activo=True` | Pulso `START` | `START` ignorado; aviso en log (*requiere RESET*). | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-07` | Recuperación con `HOME` | `STOP` liberado, `paro_activo=True` | Pulso `HOME` | Va a `Home`; mantiene `FAULT=1` hasta `RESET`. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-08` | `RESET` + `START` | `STOP` liberado, `paro_activo=True` | `RESET`, luego `START` | Limpia `FAULT`/`DONE`, activa `READY=1`, ejecuta rutina completa. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-09` | Cambio de `d` en vivo | `READY=1`, `d=18.0` | Cambiar `d` y `Aplicar d` | `encajar()` usa el nuevo valor `200 + d` mm. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-10` | Cierre ordenado HMI | Programa corriendo | *Terminar programa principal* | `HMI_SALIR=1`, termina limpiamente, estado *Programa detenido*. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |

### 9.2 Indicadores de desempeño de la línea (10 ciclos manual vs. automatizado)

| Indicador | Meta declarada | Resultado manual | Resultado automatizado | Observaciones |
| :--- | :---: | :---: | :---: | :--- |
| Exactitud de clasificación | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| Éxito de recogida/colocación | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| Éxito de transferencia | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| Éxito de montaje | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| Tiempo de ciclo (por estación y global) | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| Consistencia geométrica | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| Disponibilidad de la línea | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |

- **Fallas encontradas y análisis:** `[POR COMPLETAR: documentar incidencias en simulación y laboratorio]`.

### 9.3 Resultados de fabricación y sujeción de los soportes CAD

Los tres diseños fueron impresos en 3D y probados físicamente con tubería y accesorios comerciales de **PVC de 1/2"** (Pavco Wavin).

#### Resultado Modelo 1 — Soporte vertical compacto

![Resultado físico Modelo 1](08_simulaciones_cad/fotos/resultado_soporte_1.jpeg)

- **Fabricación:** Impresión 3D en filamento morado, acabado uniforme y tolerancia ajustada al diámetro exterior del tubo.
- **Desempeño de sujeción:** Mantiene el tubo de PVC de 1/2" completamente vertical y centrado con mínima ocupación espacial. Por su huella reducida, requiere fijación mecánica a la mesa mediante sus orificios laterales para absorber fuerzas laterales durante la operación del robot.

#### Resultado Modelo 2 — Soporte vertical con placa estabilizadora tipo panal

![Resultado físico Modelo 2](08_simulaciones_cad/fotos/resultado_soporte_2.jpeg)

- **Fabricación:** Impresión 3D en filamento morado con estructura aligerada tipo panal de abeja correctamente definida.
- **Desempeño de sujeción:** Sostiene el tubo de PVC de 1/2" en posición vertical con una estabilidad notablemente superior frente al vuelco gracias a la mayor área de apoyo de la placa base. El collarín central guía y retiene la base del tubo sin holguras excesivas, permitiendo una extracción vertical limpia.

#### Resultado Modelo 3 — Soporte horizontal tipo cuna

![Resultado físico Modelo 3](08_simulaciones_cad/fotos/resultado_soporte_3.jpeg)

- **Fabricación:** Impresión 3D en filamento blanco con el mismo patrón base hexagonal y apoyos laterales en cuna.
- **Desempeño de sujeción:** Aloja con precisión una unión recta de PVC de 1/2" en posición horizontal, evitando que ruede sobre la mesa y manteniendo ambos extremos despejados para facilitar el acople de tubos o el agarre superior por parte del efector final.

#### Resumen comparativo de resultados físicos

| Modelo | Estabilidad autónoma | Huella en mesa | Ajuste con PVC 1/2" | Uso recomendado en la celda | Observaciones / Parámetros de impresión |
| :---: | :---: | :---: | :---: | :--- | :--- |
| **Modelo 1** | Media *(requiere anclaje)* | Muy baja | Ajustado (vertical) | Puestos fijos atornillados a la mesa | `[POR COMPLETAR: material, relleno % y tiempo de impresión]` |
| **Modelo 2** | Alta | Media-alta | Ajustado (vertical) | Alimentación vertical de tubos de PVC | `[POR COMPLETAR: material, relleno % y tiempo de impresión]` |
| **Modelo 3** | Alta | Media-alta | Ajustado (horizontal) | Sujeción de uniones rectas para ensamble | `[POR COMPLETAR: material, relleno % y tiempo de impresión]` |

---

## 10. Vídeos y evidencias (`10_videos_evidencias/`)

- **Enlace al vídeo final:** `[POR COMPLETAR: enlace de YouTube / Drive — incluir introducción institucional de LabSIR]`.
- **Guion sugerido:**
  1. Introducción institucional de LabSIR.
  2. Presentación de la línea completa y participación de cada integrante.
  3. Demostración de la Estación 3 (Yaskawa Motoman MH6) en RoboDK + HMI: selección de rutinas, ejecución, `STOP` en movimiento, recuperación con `HOME`/`RESET` y ajuste de `d`.
  4. Demostración de las demás estaciones y funcionamiento real `[POR COMPLETAR]`.
- **Capturas pendientes en `10_videos_evidencias/img/`:**
  - [ ] `hmi_idle.png`, `hmi_run.png`, `hmi_stop_fault.png`, `hmi_done.png`
  - [ ] `robodk_estacion.png`, `robodk_frames_targets.png`

---

## 11. Responsables y bitácora (`responsables.md`)

### 11.1 Matriz de responsabilidades

| Integrante | Estación | Rol principal | Evidencia verificable | Estado |
| :--- | :---: | :--- | :--- | :---: |
| `[POR COMPLETAR: Nombre 1]` | Estación 3 | Programación Motoman MH6 (`proyecto_v2.py`), HMI (`panel_grap_hmi.py`) y documentación | Código, simulación, E/S y README | En curso |
| `[POR COMPLETAR: Nombre 2]` | Estación 3 | `[POR COMPLETAR: CAD / simulación / pruebas]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| `[POR COMPLETAR: Equipo E1]` | Estación 1 | ABB Caín + Pincher P1 + Visión | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| `[POR COMPLETAR: Equipo E2]` | Estación 2 | Epson Junior + Pincher P2 | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| `[POR COMPLETAR: Equipo E4]` | Estación 4 | ABB Abel + Pincher P4 | `[POR COMPLETAR]` | `[POR COMPLETAR]` |

### 11.2 Bitácora cronológica (Estación 3)

| Fecha | Autor | Cambio / Actividad | Aporte al proyecto | Lecciones aprendidas |
| :--- | :--- | :--- | :--- | :--- |
| `[POR COMPLETAR]` | `[POR COMPLETAR]` | Migración de script base a control por E/S simuladas y HMI externo en `tkinter`. | Separación de interfaz y lógica; vigilancia de `STOP` en movimiento. | `getDI()`/`getParam()` devuelven texto; es obligatorio convertir a número (`a_bit`) para no evaluar `"0"` como verdadero. |
| `[POR COMPLETAR]` | `[POR COMPLETAR]` | Búsqueda de targets restringida por frame padre (`Mesa` y `Pieza`). | Resolvió ambigüedad entre los dos `Target 2` de la estación. | En RoboDK conviene buscar targets en `frame.Childs()` cuando hay nombres repetidos. |
| `[POR COMPLETAR]` | `[POR COMPLETAR]` | Definición de alcance sin Pincher P3. | Se fijó el puesto de pieza para garantizar operación autónoma del Motoman MH6. | Documentar tempranamente dependencias entre equipos evita bloqueos de integración. |
| `[POR COMPLETAR]` | `[POR COMPLETAR]` | Diseño CAD e impresión 3D de 3 soportes (*fixtures*) para tubería y uniones de PVC de 1/2". | Validación física de sujeción vertical (compacta y con placa panal) y horizontal (cuna para unión). | El entramado hexagonal reduce material manteniendo estabilidad; el soporte compacto requiere fijación a mesa. |

---

## Checklist rápido de pendientes antes de la entrega

- [ ] **Estación 3:** confirmar si la Rutina 2 (Unión) queda en `Target arriba` o igual a Rutina 1 (`izq` + `der`).
- [ ] **Estación 3:** eliminar el método duplicado `_actualizar_rutina_label` en `07_hmi_integracion/panel_grap_hmi.py`.
- [ ] **Estación 3 / CAD:** subir las 3 fotos (`resultado_soporte_1.jpeg`, `resultado_soporte_2.jpeg`, `resultado_soporte_3.jpeg`) a `08_simulaciones_cad/fotos/` y los archivos `.step`/`.stl` a `08_simulaciones_cad/cad/`.
- [ ] **Estación 3:** subir archivo `.rdk`, capturas en `10_videos_evidencias/img/`, planos en `08_simulaciones_cad/planos/` y diligenciar `PR-01` a `PR-10`.
- [ ] **Línea global:** completar secciones de Estaciones 1, 2, 4, Visión Artificial, HMI común, tabla de indicadores (10 ciclos) y enlace al vídeo final.
