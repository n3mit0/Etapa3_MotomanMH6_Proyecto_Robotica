<div align="center">
<picture>
    <source srcset="https://imgur.com/5bYAzsb.png" media="(prefers-color-scheme: dark)">
    <source srcset="https://imgur.com/Os03JoE.png" media="(prefers-color-scheme: light)">
    <img src="https://imgur.com/Os03JoE.png" alt="Escudo UNAL" width="350px">
</picture>

<h3>Curso de Robótica 2026-II · LabSIR</h3>

<h1>Estación 3: Ensamblaje Automatizado de Tuberías de PVC con Yaskawa Motoman MH6</h1>

<h2>Profesores: <br>Pedro Fabián Cárdenas Herrera <br> Manuel Felipe Carranza Montenegro</h2>

<h4>Diego Barragan <br>
    Julieth Rojas <br>
    Isaac Jordan <br>
    Felipe Vargas
</h4>

<p>
  <img alt="Yaskawa" src="https://img.shields.io/badge/Yaskawa-Motoman%20MH6-FFE500?logo=Yaskawa&logoColor=black">
  <img alt="RoboDK" src="https://img.shields.io/badge/Simulación-RoboDK-0078D7">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white">
</p>
</div>

---

## Tabla de contenido

- [Descripción y alcance del proyecto](#descripción-y-alcance-del-proyecto)
- [Objetivos](#objetivos)
- [Integrantes del equipo](#integrantes-del-equipo)
- [Estructura del repositorio](#estructura-del-repositorio)
- [1. Contexto de arquitectura global y seguridad](#1-contexto-de-arquitectura-global-y-seguridad)
  - [1.1 Modos de operación y recetas de la línea LabSIR](#11-modos-de-operación-y-recetas-de-la-línea-labsir)
  - [1.2 Ubicación de la Estación 3 en el flujo de la línea](#12-ubicación-de-la-estación-3-en-el-flujo-de-la-línea)
  - [1.3 Distribución de celda y seguridad](#13-distribución-de-celda-y-seguridad)
- [2. Estación 3 — Ensamble con Yaskawa Motoman MH6](#2-estación-3--ensamble-con-yaskawa-motoman-mh6)
  - [2.1 Equipos y alcance implementado](#21-equipos-y-alcance-implementado)
  - [2.2 Rutinas implementadas en `proyecto_v2.py`](#22-rutinas-implementadas-en-proyecto_v2py)
  - [2.3 Sistemas de referencia (Frames y Targets) y parámetros](#23-sistemas-de-referencia-frames-y-targets-y-parámetros)
  - [2.4 Arquitectura y simulación de E/S (Simulación vs. Controlador real)](#24-arquitectura-y-simulación-de-es-simulación-vs-controlador-real)
  - [2.5 Diagramas de flujo y manejo de fallas](#25-diagramas-de-flujo-y-manejo-de-fallas)
  - [2.6 Instrucciones de ejecución (Estación 3)](#26-instrucciones-de-ejecución-estación-3)
- [3. HMI local y protocolo de integración (`HMI/`)](#3-hmi-local-y-protocolo-de-integración-hmi)
  - [3.1 Estados funcionales comunes](#31-estados-funcionales-comunes)
  - [3.2 Diagrama de estados y protocolo de coordinación](#32-diagrama-de-estados-y-protocolo-de-coordinación-diseño-objetivo-para-futura-integración)
  - [3.3 HMI local implementado para Estación 3 (`panel_grap_hmi.py`)](#33-hmi-local-implementado-para-estación-3-panel_grap_hmipy)
- [4. Simulación y diseño mecánico](#4-simulación-y-diseño-mecánico)
  - [4.1 Simulación en RoboDK](#41-simulación-en-robodk)
  - [4.2 Documentación técnica y verificación mecánica](#42-documentación-técnica-y-verificación-mecánica)
  - [4.3 Modelos CAD y fabricación física (Impresión 3D)](#43-modelos-cad-y-fabricación-física-impresión-3d)
- [5. Pruebas y resultados](#5-pruebas-y-resultados)
  - [5.1 Matriz de pruebas funcionales — Simulación Estación 3](#51-matriz-de-pruebas-funcionales--simulación-estación-3-yaskawa-motoman-mh6)
  - [5.2 Indicadores de desempeño de la Estación 3](#52-indicadores-de-desempeño-de-la-estación-3-manual-vs-simulación-automatizada)
- [6. Vídeos y evidencias](#6-vídeos-y-evidencias)
- [7. Responsables y bitácora](#7-responsables-y-bitácora)
- [Checklist de pendientes antes de la entrega](#checklist-de-pendientes-antes-de-la-entrega)

---

## Descripción y alcance del proyecto

Este repositorio constituye el informe técnico y la documentación completa del desarrollo de la **Estación 3 (Ensamblaje)** de la línea de producción automatizada del laboratorio **LabSIR** (Universidad Nacional de Colombia), orientada al ensamblaje desmontable (sin adhesivos) de accesorios y tubería comercial de **PVC de 1/2"** según receta.

### Alcance específico y limitaciones de integración e implementación

1. **No integración del robot auxiliar PhantomX Pincher P3:** Originalmente, la Estación 3 estaba planteada como una celda coordinada entre el manipulador industrial **Yaskawa Motoman MH6 ("El Chambeador")** y el robot auxiliar **PhantomX Pincher X100 (P3)**. Sin embargo, **no fue posible integrar el Pincher P3** debido a la falta de respuesta y comunicación por parte del equipo responsable de dicho subsistema. Por ello, se asumieron puestos fijos de alimentación y posicionamiento mediante soportes (*fixtures*) diseñados en CAD e impresos en 3D.
2. **Validación en simulación completa (sin implementación física en el robot real):** Debido a que **el laboratorista de LabSIR no se encontraba disponible** durante la fase de pruebas, **no fue posible realizar la implementación física sobre el robot real Yaskawa Motoman MH6**. En consecuencia, el proyecto se validó mediante la **simulación completa en RoboDK totalmente integrada con la interfaz gráfica HMI**, complementada con la fabricación física en impresión 3D del gripper y las bases de sujeción.

Las demás estaciones de la línea global (Estaciones 1, 2, 4 y Visión Artificial) corresponden a otros equipos del curso y se referencian únicamente como contexto de integración.

---

## Objetivos

- Diseñar, programar y simular de forma completa la lógica de control *Pick & Place* y ensamblaje de la **Estación 3** para el robot **Yaskawa Motoman MH6** en RoboDK (Python).
- Implementar una arquitectura de entradas/salidas digitales (E/S) con abstracción entre entorno simulado y controlador real (`DX100`), incluyendo manejo seguro de paro (`STOP`), recuperación (`HOME`) y reinicio (`RESET`).
- Desarrollar una interfaz humano-máquina (**HMI local**) en `tkinter` conectada en tiempo real con RoboDK, diseñada para ser intuitiva para el operador y visualmente armoniosa con las piezas físicas impresas en 3D (paleta blanco y lila).
- Diseñar en CAD y fabricar físicamente mediante impresión 3D el efector final (`Gripper`) y los soportes (*fixtures*) requeridos para la sujeción repetible de tubería y accesorios de PVC de 1/2".
- Documentar procedimientos, pruebas en simulación, evidencias y arquitectura de coordinación preparada para una futura integración con las demás estaciones de la línea LabSIR.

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

### Isaac Jordan

- **Nombre completo:** Isaac Jordán Oviedo
- **Carrera:** Ingeniería Mecatrónica
- **Correo institucional:** ijordan@unal.edu.co
- **Usuario de GitHub:** [ijordan-svg](https://github.com/ijordan-svg)
- **Rol en el equipo:** Asistente
- **Intereses:** Videojuegos - Aprender - Automatización - Coordinación de Trabajo en Equipo
- **Descripción breve:**  
  Estudiante de Ingeniería Mecatrónica, interesado en el desarrollo de proyectos relacionados con la electrónica, programación y automatización. Tengo especial interés en los microcontroladores, servomecanismos, robótica y sistemas de control, así como en la integración de hardware y software para el desarrollo de soluciones tecnológicas. Me caracterizo por mis habilidades de trabajo en equipo, gestión de recursos y coordinación de grupos de trabajo, acompañadas de una comunicación asertiva y capacidad para resolver problemas. Me motiva el aprendizaje continuo y la aplicación de mis conocimientos en proyectos prácticos e innovadores.

---

### Felipe Vargas

- **Nombre completo:** Luis Felipe Vargas Bernal
- **Carrera:** Ingeniería Mecatrónica
- **Correo institucional:** luvargasbe@unal.edu.co
- **Usuario de GitHub:** felipeVargas18
- **Rol en el equipo:** Control y operación del manipulador
- **Intereses:** Control, sensores y actuadores, automatización, robótica industrial, electrónica
- **Descripción breve:**  
  Estudiante de octavo semestre de Ingeniería Mecatrónica de la Universidad Nacional de Colombia.

---

## Estructura del repositorio

```text
Etapa3_MotomanMH6_Proyecto_Robotica/
├── README.md
├── RoboDK/                                      # Etapa 3: Yaskawa Motoman MH6 "El Chambeador" (RoboDK / Python)
│   ├── proyecto.rdk                             # Archivo de estación virtual en RoboDK
│   ├── proyecto.py                              # Primera versión del programa de control del Motoman MH6
│   └── proyecto_v2.py                           # Programa principal de control del Motoman MH6
├── HMI/                                         # HMI local Estación 3 y protocolo de coordinación
│   ├── panel_hmi.py                             # Primera versión de la interfaz HMI
│   └── panel_grap_hmi.py                        # Interfaz gráfica en tkinter conectada a RoboDK (Estación 3)
├── CAD/                                         # Modelos CAD (.step) del gripper y soportes (fixtures)
│   ├── Base for T.step                          # Archivo .step de la base de la receta
│   ├── Base for pipe.step                       # Archivo .step de la base de los tubos
│   └── Gripper.step                             # Archivo .step del gripper
└── Images/                                      # Imágenes, capturas de simulación y recursos gráficos
    ├── hmi.png                                  # Captura de la interfaz HMI local
    ├── frames.png                               # Vista de sistemas de referencia en RoboDK
    ├── robodk_frames_targets.png                # Árbol de frames y targets en RoboDK
    ├── resultado_baseT.jpeg                     # Resultado físico base de la receta
    ├── resultado_pipe.jpeg                      # Resultado físico base del tubo
    ├── resultado_gripper.jpeg                   # Resultado físico gripper
    ├── te_icon.png                              # Icono Te (receta 1)
    ├── codo_icon.png                            # Icono codo (receta 2)
    └── union_icon.png                           # Icono unión (receta 3)
```

---

## 1. Contexto de arquitectura global y seguridad

### 1.1 Modos de operación y recetas de la línea LabSIR

La línea global está concebida para operar sobre accesorios comerciales de **PVC de 1/2"** (tubos rectos, uniones, codos de 90° y tees) mediante uniones desmontables sin adhesivos, bajo dos modos generales:

- **Modo C (Clasificación y distribución):** identifica, orienta, transfiere y clasifica las piezas sin inserción.
- **Modo E (Clasificación y ensamblaje):** clasifica, orienta, ensambla por presión controlada y verifica el subconjunto según receta.

La **Estación 3** participa directamente en las recetas del **Modo E**:

| Código | Resultado | Criterio de finalización | Cobertura en Estación 3 |
| :---: | :--- | :--- | :---: |
| `C0` | Lote de accesorios clasificados | Accesorios identificados, orientados y distribuidos sin inserción. | No aplica (Estaciones 1, 2 y 4) |
| `E1` | Ensamble lineal | Dos tramos cortos de tubo montados en extremos opuestos de una unión recta. | **Rutina 2** (`proyecto_v2.py`) |
| `E2` | Ensamble en L | Dos tramos montados en un codo con la orientación especificada por la receta. | **Rutina 3** (`proyecto_v2.py`) |
| `E3` | Ensamble en T | Dos o tres tramos montados en una conexión T, según el útil definido. | **Rutina 1** (`proyecto_v2.py`) |

### 1.2 Ubicación de la Estación 3 en el flujo de la línea

| Etapa | Robot industrial | Robot auxiliar | Software | Función | Estado en este repositorio |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | ABB IRB 140 `"Caín"` | Pincher X100 - P1 | RobotStudio (RAPID) | Identificación, preseparación y clasificación | Fuera de alcance |
| 2 | Epson T3 401S `"Junior"` | Pincher X100 - P2 | EPSON RC+ (SPEL+) | Selección, orientación y alimentación del útil | Fuera de alcance |
| **3** | **Yaskawa Motoman MH6 `"El Chambeador"`** | **Pincher X100 - P3 *(no integrado)*** | **RoboDK (Python)** | **Sujeción guiada por útil e inserción controlada** | **Simulación completa + HMI (solo MH6)** |
| 4 | ABB IRB 140 `"Abel"` | Pincher X100 - P4 | RobotStudio (RAPID) | Inspección, aceptación y distribución final | Fuera de alcance |

```mermaid
flowchart LR
    E1["Estación 1: ABB Caín + P1<br>(Otro equipo)"] -.-> E2["Estación 2: Epson Junior + P2<br>(Otro equipo)"]
    E2 -.-> E3["Estación 3: Yaskawa Motoman MH6<br>Simulación completa + HMI (sin Pincher P3)<br><b>IMPLEMENTADO EN ESTE REPOSITORIO</b>"]
    E3 -.-> E4["Estación 4: ABB Abel + P4<br>(Otro equipo)"]
```

### 1.3 Distribución de celda y seguridad

El siguiente plano-planta documenta la disposición espacial de referencia de la **Estación 3** para un futuro despliegue físico en **LabSIR** (recordando que en esta entrega la validación se realizó en simulación completa en RoboDK integrada con el HMI, sin intervención sobre el robot real ni integración del robot auxiliar Pincher P3).

![Plano-planta de la Estación 3: Yaskawa Motoman MH6](Images/plano_planta_estacion3.jpeg)

*Vista superior. Cotas en metros (excepto fixtures en milímetros). Según la nota del plano, las distancias entre elementos se toman entre centros y los bloques de breakers/totalizador se representan de forma esquemática.*

#### 1.3.1 Dimensiones y distribución de planta

| Elemento | Equivalencia en repositorio / CAD | Dimensiones | Ubicación / separación acotada | Observaciones |
| :--- | :--- | :---: | :--- | :--- |
| **Robot Yaskawa Motoman MH6 sobre riel** | Robot principal (`RoboDK/proyecto.rdk`) | Ancho del riel: `0.80 m` *(longitud total no acotada)* | Referencia central de la celda; frente orientado hacia la mesa de trabajo | Barra de escala de `1 m` incluida como referencia visual. |
| **Mesa de trabajo** | Frame `Mesa` | `1.20 m × 0.60 m` | A `0.40 m` al frente del borde del riel | Aloja los dos *fixtures* fijos de alimentación y ensamble. |
| **Fixture: Dispensador de tubos** | `CAD/Base for pipe.step` (`Target 2`) | `140 mm × 200 mm` | Lado izquierdo de la mesa en vista superior | Posiciona los tramos de tubo de PVC de 1/2" para el *pick*. |
| **Fixture: Sujeción de joints** | `CAD/Base for T.step` (frame `Pieza`) | `140 mm × 200 mm` | Lado derecho de la mesa; separado `150 mm` del dispensador | Sostiene la pieza base (T, unión o codo) durante el encaje. |
| **Eje externo** | Hardware auxiliar de estación | `1.16 m × 0.50 m` | `1.15 m` hacia atrás del riel y `0.90 m` a la derecha del robot* | *Desde la orientación frontal del robot (flecha roja), su derecha corresponde al lado izquierdo de la vista superior. |
| **Controlador Yaskawa** | Controlador previsto (`DX100`, por verificar en placa) | `0.80 m × 0.65 m` | `2.46 m` respecto al eje/base del robot | Ubicado en la zona posterior, fuera del frente operativo. |
| **Breakers** | Protecciones eléctricas *(esquemático)* | Esquemático | `0.80 m` lateralmente respecto al controlador | Bloque de alimentación eléctrica. |
| **Totalizador** | Seccionamiento principal *(esquemático)* | Esquemático | `0.93 m` respecto a los *breakers* | Cota vertical de referencia superior del área de alimentación: `0.60 m`. |

**Ocupación de la mesa y zona de alcance:**
- **Aprovechamiento de la mesa:** ambos *fixtures* y su separación (`140 mm + 150 mm + 140 mm`) ocupan `430 mm × 200 mm` (`0.43 m × 0.20 m`), dejando un margen libre acumulado de `0.77 m` en el ancho y `0.40 m` en la profundidad de la mesa de `1.20 m × 0.60 m` (si se disponen centrados, quedan `~385 mm` libres a cada lado y `~200 mm` adelante y atrás).
- **Zona de alcance del robot:** el plano-planta actual **no traza la envolvente cinemática ni el radio de alcance máximo** del Motoman MH6 (queda pendiente superponer el volumen de alcance real desde RoboDK/catálogo antes de un montaje físico). Operativamente, la zona de trabajo activa se concentra al frente del riel sobre la mesa (separada `0.40 m`), mientras que el controlador (`2.46 m`) y el bloque de alimentación (*breakers* y totalizador) quedan retirados de esa zona frontal para facilitar el acceso del operador.

#### 1.3.2 Evaluación preliminar de riesgos e interbloqueos (para futuro despliegue físico)

**Evaluación de riesgos asociada a la distribución:**

| Zona / Peligro | Escenario de riesgo | Riesgo estimado | Medida de mitigación requerida antes de operar en físico |
| :--- | :--- | :---: | :--- |
| **Frente del robot y mesa** *(riel + `0.40 m` + mesa)* | Impacto o atrapamiento por movimiento del brazo a velocidad automática (`300 mm/s` en código) o desplazamiento sobre el riel. | **Alto** | Delimitación física (resguardos perimetrales o cortinas/escáneres de seguridad) y prohibición de acceso durante ciclos automáticos. |
| **Zona posterior / eje externo** *(`1.15 m` atrás del riel)* | Interferencia mecánica o atrapamiento si el robot gira hacia atrás o se habilita el eje externo sin zona restringida. | **Alto** | Límites suaves/duros de eje en el controlador, validación de trayectoria en simulación y verificación de separación libre antes de energizar. |
| **Mesa y *fixtures*** *(`140 × 200 mm`)* | Desplazamiento del soporte, colisión o sobreesfuerzo durante la inserción axial (`200.0 + d mm`, con `D_INICIAL = 18.0 mm`). | **Medio** | Anclaje rígido de mesa y *fixtures*, verificación dimensional de PVC de 1/2" y calibración progresiva de `d` a baja velocidad. |
| **Efector final (`Gripper`)** | Caída o proyección de un tramo de tubo PVC durante el traslado o ante corte de energía/paro. | **Medio** | Validar fuerza y mecanismo de retención física ante pérdida de alimentación; mantener área despejada bajo la trayectoria. |
| **Área de alimentación** *(controlador, breakers y totalizador)* | Riesgo eléctrico o energización accidental durante ajustes mecánicos o mantenimiento de *fixtures*. | **Alto** | Procedimiento de bloqueo y etiquetado (LOTO) en *breakers*/totalizador y acceso exclusivo por personal autorizado. |
| **Operación HMI** *(`panel_grap_hmi.py`)* | Confundir el botón `STOP` en pantalla con un paro de emergencia cableado. | **Medio–Alto** | Señalización clara junto al puesto de operación y disponibilidad inmediata de E-Stop físico cableado. |

**Interbloqueos: estado actual vs. requerimientos para despliegue físico:**

| Tipo | Interbloqueo / Mecanismo | Estado | Función |
| :--- | :--- | :---: | :--- |
| **Lógico (software)** | Prioridad de `STOP` (`DI_STOP`) y frenado en movimiento (`STOP_EN_MOVIMIENTO = True`) | **Implementado (simulación)** | Sondea `DI_STOP` durante `MoveJ`/`MoveL` no bloqueantes, ejecuta `robot.Stop()` y corta la rutina activa. |
| **Lógico (software)** | Enclavamiento `paro_activo` (`FAULT=1`, `WAIT=1`) | **Implementado (simulación)** | Bloquea nuevas órdenes `START` hasta liberar `STOP` y aplicar `RESET`. |
| **Lógico (software)** | Retención de pieza ante paro | **Implementado (simulación)** | Al activarse `STOP`, no ejecuta `DetachAll` para evitar soltar la pieza en el aire. |
| **Lógico (software)** | Recuperación segura con `HOME` | **Implementado (simulación)** | Permite retornar a `Home` tras liberar `STOP`, pero mantiene `FAULT=1` hasta ejecutar `RESET`. |
| **Lógico (software)** | Validación de rutina y flancos (`0→1`) | **Implementado (simulación)** | Ignora `START` si `R1=0, R2=0` y evita redisparos por pulsos sostenidos en `START`, `HOME` y `RESET`. |
| **Físico (hardware)** | Paro de emergencia cableado (**E-Stop**) | **Pendiente (futuro despliegue)** | Corta potencia a los servomotores directamente desde el circuito de seguridad del controlador. |
| **Físico (hardware)** | Resguardo perimetral / enclavamiento de puerta o cortina de luz | **Pendiente (futuro despliegue)** | Interrumpe el modo automático al detectarse ingreso humano a la envolvente del robot. |
| **Físico (hardware)** | Enclavamiento de riel y eje externo | **Pendiente (futuro despliegue)** | Impide movimientos simultáneos no coordinados o colisiones fuera del área frontal de la mesa. |
| **Línea global** | *Handshaking* con Estaciones 2 y 4 (`REQ_IN`, `READY_IN`, `ACK`, `ZONE_CLEAR`) | **Propuesto (futuro despliegue)** | Evita colisiones en zonas de transferencia compartida cuando se integre la línea completa. |

#### 1.3.3 Procedimiento de puesta en marcha, parada y recuperación (futuro despliegue físico en LabSIR)

1. **Puesta en marcha:** verificar área frontal y posterior despejadas, *fixtures* anclados y sin obstáculos → confirmar *breakers* y totalizador habilitados bajo supervisión → energizar controlador → verificar `E-Stop` liberado y ausencia de fallas → comprobar en primera prueba en modo **TEACH** (`<= 250 mm/s`) la alineación de `Home`, `Target 2` y `Pieza` antes de pasar a automático y confirmar `IDLE=1`, `READY=1`.
2. **Parada normal:** esperar a que finalice la rutina en curso (`DONE=1`, robot en `Home`) → pulsar **Terminar programa principal** en el HMI (`HMI_SALIR = 1`) → deshabilitar servos y cortar alimentación en el controlador/totalizador según protocolo de LabSIR.
3. **Parada de emergencia y recuperación:** ante cualquier anomalía física, accionar el **E-Stop físico** (y no únicamente el `STOP` del HMI) → asegurar la celda y corregir la causa → liberar `E-Stop` y restaurar energía/servos → si se activó `STOP` lógico, liberarlo en el HMI → *(opcional)* ejecutar `HOME` para llevar el manipulador a posición segura → pulsar `RESET` para limpiar `FAULT` y volver a `READY=1`.

> **ADVERTENCIA CRÍTICA DE SEGURIDAD (Para un futuro despliegue en robot real):**
> 1. El robot **Yaskawa Motoman MH6** es un manipulador industrial estándar y **no** cuenta con certificación colaborativa para contacto humano. Debe mantenerse el área de trabajo despejada durante cualquier prueba física.
> 2. El botón **STOP** por software en el HMI (`panel_grap_hmi.py`) y la señal `DI_STOP` en Python **NO reemplazan el paro de emergencia físico (E-Stop cableado)** del controlador Yaskawa (`DX100`, por confirmar en placa al desplegar).
> 3. En caso de llevar el programa al laboratorio real (LabSIR) con presencia del laboratorista: ejecutar las primeras pruebas en modo **TEACH** a velocidad reducida (`<= 250 mm/s`) con hombre muerto (*deadman switch*) activo y supervisión docente.
## 2. Estación 3 — Ensamble con Yaskawa Motoman MH6

**Archivo principal:** `RoboDK/proyecto_v2.py`.

### 2.1 Equipos y alcance implementado

- **Robot principal:** Yaskawa Motoman MH6 `"El Chambeador"` (validado mediante simulación completa en RoboDK).
- **Controlador físico objetivo:** Yaskawa `DX100` *(sin implementación física por ausencia del laboratorista; código preparado con abstracción de E/S)*.
- **Robot auxiliar previsto:** PhantomX Pincher X100 (`P3`) — **no integrado** por falta de respuesta del equipo responsable; la sujeción de la pieza base y de los tubos se resuelve mediante *fixtures* fijos impresos en 3D.
- **Herramienta (efector final):** `Gripper` (definido en código como `NOMBRE_TOOL = "Gripper"`, con respaldo automático a la herramienta vinculada al robot; en simulación utiliza `tool.AttachClosest()` para agarre y `tool.DetachAll(frame)` para liberación).
- **Software:** RoboDK y Python 3.10+ (`robodk`, `tkinter`).

### 2.2 Rutinas implementadas en `proyecto_v2.py`

La estación ejecuta la toma (*pick*) de tubos desde un puesto fijo (`Target 2`) y su inserción/encaje (*place*) sobre la pieza base según la combinación binaria de `R2 R1` enviada desde el HMI:

| Código (`R2 R1`) | Valor `rutina = R1 \| (R2 << 1)` | Nombre en código (`NOMBRES_RUTINAS`) | Receta global asociada | Comportamiento **real** en `proyecto_v2.py` |
| :---: | :---: | :--- | :---: | :--- |
| `0 0` | `0` | Ninguna | — | `START` se ignora y se registra aviso en el log. |
| `0 1` | `1` | T y dos tubos | `E3` | Coloca tubo en `Target izq`, luego en `Target der` y regresa a `Home`. |
| `1 0` | `2` | Unión | `E1` | Coloca tubo en `Target arriba` y regresa a `Home`. |
| `1 1` | `3` | Codo con ajuste a la izquierda | `E2` | Coloca tubo en `Target izq` y regresa a `Home`. |

### 2.3 Sistemas de referencia (Frames y Targets) y parámetros

![Sistemas de referencia (Frames) de la Estación 3](Images/frames.png)

![Árbol de frames y targets en RoboDK](Images/robodk_frames_targets.png)

Para evitar ambigüedad de nombres en la estación (existe otro `Target 2` dentro del sub-frame `Pieza`), la función `get_target_en_frame()` busca cada target **únicamente entre los hijos directos** de su frame padre:

| Frame padre | Ítem | Tipo | Función en la estación |
| :--- | :--- | :--- | :--- |
| Estación | `Mesa` | Frame | Marco de referencia principal (`robot.setPoseFrame(frame)`). |
| `Mesa` | `Home` | Target | Posición segura de reposo y tránsito entre operaciones. |
| `Mesa` | `Target 2` | Target | Punto de aproximación para agarre de tubo desde la base de alimentación. |
| `Mesa` | `Pieza` | Frame | Sub-frame hijo directo de `Mesa` con los destinos de ensamble sobre la receta. |
| `Pieza` | `Target izq` | Target | Destino de encaje izquierdo (rutinas 1 y 3). |
| `Pieza` | `Target der` | Target | Destino de encaje derecho (rutina 1). |
| `Pieza` | `Target arriba` | Target | Destino de encaje superior (rutina 2). |

**Parámetros de movimiento configurados en `proyecto_v2.py`:**
- Desplazamientos lineales relativos sobre el **eje Z de la herramienta (`Gripper`)**:
  - Bajada para agarre: `Z_AGARRE = +40.0 mm` (y subida `-40.0 mm`).
  - Levantamiento/retirada: `Z_LEVANTAR = -200.0 mm`.
  - Encaje: `200.0 + d` mm, con `D_INICIAL = 18.0 mm` (modificable en vivo desde el HMI mediante `HMI_D`).
- Velocidad lineal: `VELOCIDAD_MM_S = 300 mm/s` | Blending/rounding: `ROUNDING_MM = 5 mm`.
- Vigilancia de paro en movimiento: `STOP_EN_MOVIMIENTO = True` (emplea movimientos no bloqueantes `blocking=False` + sondeo con `robot.Busy()` + frenado inmediato con `robot.Stop()`).

### 2.4 Arquitectura y simulación de E/S (Simulación vs. Controlador real)

El controlador selecciona automáticamente el modo de E/S evaluando `RDK.RunMode() == RUNMODE_SIMULATE`:
- **En simulación (modo validado en este proyecto):** `leer_di()` lee `RDK.getParam("DI_<nombre>")`; `escribir_do()` actualiza `robot.setDO()` y refleja el valor en `RDK.setParam("DO_<nombre>", bit)`.
- **En controlador real (preparado para futuro despliegue en `DX100`):** opera directamente mediante `robot.getDI()` y `robot.setDO()`.
- **Conversión segura (`a_bit`):** convierte cadenas (`""`, `"0"`, `"0.0"`, `"1"`, `"1.0"`) a `0` o `1` numérico, evitando el error de Python de evaluar la cadena `"0"` como verdadera.

```mermaid
flowchart LR
    subgraph PC["PC de Operación / Simulación (Ejecutado)"]
        HMI["HMI local<br/>HMI/panel_grap_hmi.py"]
        PARAMS["Parámetros de estación RoboDK<br/>DI_* / DO_* / HMI_*"]
        PROG["Programa principal<br/>RoboDK/proyecto_v2.py"]
        RDK["RoboDK<br/>(RUNMODE_SIMULATE)"]
    end

    subgraph SIM["Entorno Simulado (Validado)"]
        ROB_SIM["Yaskawa Motoman MH6<br/>+ Tool Gripper"]
    end

    subgraph REAL["Entorno Real (Preparado - No ejecutado por ausencia de laboratorista)"]
        CTRL["Controlador Yaskawa DX100<br/>E/S físicas (getDI / setDO)"]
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

| Señal | Tipo | N.º controlador (configurado) | Parámetro simulación | Comportamiento | Descripción |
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

### 2.5 Diagramas de flujo y manejo de fallas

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
    C --> D["MoveL Tool Z +40 mm"]
    D --> E["agarrar: WAIT=1, pausa 0.5s, AttachClosest, WAIT=0"]
    E --> F["MoveL Tool Z -40 mm"]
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
    EX --> ACT["paro_activo = True<br/>RUN=0, READY=0, IDLE=0, FAULT=1, WAIT=1<br/>Nota: NO ejecuta DetachAll -> la pieza no se suelta"]
    ACT --> LIB["Operador libera botón STOP"]
    LIB --> REC{"¿Recuperación?"}
    REC -- HOME --> H["MoveJ Home<br/>Al terminar sigue FAULT=1 hasta RESET"] --> REC
    REC -- RESET --> RES["paro_activo=False, FAULT=0, WAIT=0<br/>IDLE=1, READY=1, DONE=0"]
    RES --> LISTO(["Listo para nuevo START"])
```

### 2.6 Instrucciones de ejecución (Estación 3)

**Requisitos:** Python 3.10+ (usa `match/case`), RoboDK instalado y paquete `robodk`.

1. Instalar la API de RoboDK:
   ```bash
   pip install robodk
   ```
2. Abrir la estación en RoboDK: `RoboDK/proyecto.rdk`.
3. Ejecutar el programa principal dentro de RoboDK o desde una primera terminal:
   ```bash
   python RoboDK/proyecto_v2.py
   ```
4. Seleccionar el robot **Yaskawa Motoman MH6** en el diálogo emergente.
5. En una segunda terminal, lanzar el HMI local:
   ```bash
   python HMI/panel_grap_hmi.py
   ```
6. Al finalizar, pulsar **Terminar programa principal** en el HMI y cerrar la ventana.

---

## 3. HMI local y protocolo de integración (`HMI/`)

**Archivo en el repositorio:** `HMI/panel_grap_hmi.py`.

### 3.1 Estados funcionales comunes

| Estado | Salida en código | Comportamiento actual en `proyecto_v2.py` | Correspondencia |
| :--- | :--- | :--- | :--- |
| `IDLE` | `DO_IDLE` | `1` al iniciar, al terminar sin paro, tras `RESET` y al cerrar. `0` durante movimiento o paro. | **Cumple**. |
| `READY` | `DO_READY` | `1` solo cuando el robot está parado y sin `paro_activo`. `0` durante `RUN` o tras `STOP`. | **Cumple**. |
| `RUN` | `DO_RUN` | `1` mientras ejecuta rutina o movimiento `HOME`. `0` al finalizar o ante `STOP`. | **Cumple**. |
| `WAIT` | `DO_WAIT` | `1` en pausas de `0.5 s` de `agarrar()`/`soltar()` y tras `STOP` esperando `RESET`. | **Parcial:** falta espera de transferencia externa. |
| `FAULT` | `DO_FAULT` | `1` al activar `STOP` (enclavado en `paro_activo = True`) hasta `RESET`. | **Aproximado:** no incluye sensores de falla de agarre o timeout. |
| `DONE` | `DO_DONE` | `1` al completar rutina sin interrupciones; se limpia al iniciar otra rutina o con `RESET`. | **Cumple**. |

### 3.2 Diagrama de estados y protocolo de coordinación (Diseño objetivo para futura integración)

Aunque la Estación 3 opera de manera autónoma en simulación en esta entrega, se definió el diagrama de estados y la secuencia de *handshaking* para integrarla con las Estaciones 2 y 4:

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

### 3.3 HMI local implementado para Estación 3 (`panel_grap_hmi.py`)

La interfaz gráfica fue desarrollada en `tkinter` con widgets personalizados (`BarraProgresoRedondeada`, `BotonRedondeado`), pulsos de comando de `400 ms` (`PULSO_MS`) y ciclo de actualización cada `150 ms` (`REFRESCO_MS`).

**Enfoque de diseño y experiencia de operador:**
- **Claridad operativa:** se estructuró la pantalla con jerarquía visual limpia, iconos ilustrativos por receta (`te_icon.png`, `codo_icon.png`, `union_icon.png`), indicadores LED con halo luminoso y un registro de eventos cronológico para que cualquier operador pueda entender el estado de la estación de un vistazo y operarla sin ambigüedades.
- **Identidad estética:** se cuidó el acabado visual (bordes redondeados, contraste legible y distribución equilibrada) empleando una **paleta de colores en blanco y lila** diseñada específicamente para combinar con las piezas físicas impresas en 3D del proyecto, logrando coherencia visual entre el entorno físico y el software de control.

![HMI local de la Estación 3](Images/hmi.png)

| Elemento en pantalla | Tipo | Señal / Parámetro | Función |
| :--- | :--- | :--- | :--- |
| Indicador superior | Texto grande | `HMI_ESTADO` | Estado actual (*Listo*, *Ejecutando rutina X*, *Paro de emergencia - requiere RESET*, *Terminado*, *Programa detenido*). |
| Barra de progreso | Barra (`0–100`) | `HMI_PROGRESO` | Porcentaje de avance de la rutina en curso. |
| Botones de rutina (`1`, `2`, `3`) | Botones con icono | `DI_R1`, `DI_R2` | Seleccionan la rutina (`1` a `3`, o `0` al desactivar) y codifican automáticamente sus bits `R1`/`R2` para RoboDK. |
| `Rutina seleccionada` | Texto | Calculado | Muestra el nombre de la rutina actualmente elegida. |
| `STOP (PARO DE EMERGENCIA)` | Interruptor enclavado | `DI_STOP` | Queda activado al hacer clic (*STOP ACTIVO (clic para liberar)*); frena el movimiento. |
| `START` / `HOME` / `RESET` | Pulsadores (`400 ms`) | `DI_START`, `DI_HOME`, `DI_RESET` | Envían pulso de `1` durante `400 ms` para operar o recuperar el robot. |
| `Encaje d (mm)` + `Aplicar d` | Campo numérico + botón | `HMI_D` | Modifica en vivo la profundidad de encaje `d` (defecto `18.0 mm`). |
| LEDs `IDLE`..`DONE` | Indicadores LED (6) | `DO_IDLE`..`DO_DONE` | Estado en tiempo real de las 6 salidas digitales. |
| Registro de Eventos | Texto con scroll | `HMI_LOG` | Historial con marca de tiempo (`[HH:MM:SS]`, últimas 50 líneas). |
| `Terminar programa principal` | Botón con confirmación | `HMI_SALIR` | Detiene de forma ordenada el bucle de `proyecto_v2.py`. |

**Procedimiento de operación:**
1. **Operación normal:** verificar `IDLE` y `READY` encendidos → seleccionar rutina → ajustar `d` si aplica → pulsar `START` → esperar estado *Terminado* y LED `DONE`.
2. **Recuperación tras `STOP`:** clic en `STOP` (enciende `FAULT` y `WAIT`) → resolver causa → clic en `STOP` para liberar → *(opcional)* `HOME` → `RESET` (enciende `IDLE`/`READY`) → listo para nuevo `START`.

---

## 4. Simulación y diseño mecánico

### 4.1 Simulación en RoboDK

1. Cargar `RoboDK/proyecto.rdk`.
2. Verificar en el árbol: robot **Yaskawa Motoman MH6**, herramienta `Gripper`, frame `Mesa` (`Home`, `Target 2`, sub-frame `Pieza`) y targets hijos de `Pieza` (`Target izq`, `Target der`, `Target arriba`).
3. Confirmar modo **Simular** (clic derecho sobre `proyecto_v2` → *Ejecutar en el robot* desmarcado).

### 4.2 Documentación técnica y verificación mecánica

Los tres componentes diseñados para la Estación 3 cuentan con planos de detalle acotados en milímetros (exportables a PDF desde CAD). La verificación mecánica contrasta las cotas nominales de los planos con la geometría estándar de tubería comercial de **PVC de 1/2"** (norma NTC 382 / ASTM D1785, diámetro exterior nominal `Ø21,34 mm`) y con los parámetros de inserción configurados en `RoboDK/proyecto_v2.py`.

#### 4.2.1 Planos acotados y resumen dimensional

| Componente | Archivo CAD | Plano de referencia | Dimensiones generales (mm) | Cotas funcionales críticas (mm) |
| :--- | :--- | :--- | :---: | :--- |
| **Base de la receta (`Base for T`)** | `CAD/Base for T.step` | `Images/Base for T Drawing 1.png` *(PDF en `CAD/Planos/`)* | Placa `200 × 140` (`R5`) · Altura total `28,5` | Alojamiento central concéntrico: `Ø12,74` (interior), `Ø20,74` (centrado), `Ø28,74` (exterior); proyección del resalte `13` (`R3`); dos pines guía laterales de `8,95` de diámetro hasta `28,5` de altura total. |
| **Base de los tubos (`Base for pipe`)** | `CAD/Base for pipe.step` | `Images/Base_Pipe Drawing 1.png` *(PDF en `CAD/Planos/`)* | Placa `200 × 140 × 3` (`R5`) · Altura total `19,8` | Collarín vertical: `Ø29,38` exterior, `Ø22,18` alojamiento de tubo, `Ø15,6` orificio central; altura útil del collarín `16,8` sobre la placa; radios de transición `R5`; geometría modular perimetral de `9,24`. |
| **Efector final (`Gripper`)** | `CAD/Gripper.step` | `Images/gripper Drawing 1.png` *(PDF en `CAD/Planos/`)* | Base `40 × 40 × 10` (`R5`) · Altura total `28` | Mordaza en "C" de `18` de altura (`R5` en base, pared trasera de `7,25`): radio interior `R10,82` (`Ø21,64`), radio exterior `R12,82` (`Ø25,64`, pared elástica de `2,00`) y boca de entrada de `18,51`. Fijación: 2 taladros `Ø5,8` con avellanado `Ø9,75` (tornillería M5) y muesca frontal `R2,9` / `R4,88`. |

<details>
<summary>Ver planos técnicos acotados (Base for T, Base for pipe y Gripper)</summary>

![Plano acotado — Base for T](Images/Base%20for%20T%20Drawing%201.png)

![Plano acotado — Base for pipe](Images/Base_Pipe%20Drawing%201.png)

![Plano acotado — Gripper](Images/gripper%20Drawing%201.png)

</details>

#### 4.2.2 Verificación dimensional, tolerancias con PVC de 1/2" y sujeción del gripper

Tomando como referencia el diámetro exterior nominal de la tubería comercial de **PVC de 1/2"** (`Ø21,34 mm`, Pavco Wavin) y la geometría de los planos:

| Interfaz mecánica | Cota en plano CAD | Referencia PVC 1/2" (nominal) | Medición real (pie de rey) | Holgura / Interferencia nominal | Criterio de ajuste |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Alojamiento tubo en `Base for pipe`** | `Ø22,18 mm` | `Ø21,34 mm` (OD tubo) | `[POR COMPLETAR: Ø real tubo]` | `+0,84 mm` diametral (`+0,42 mm`/lado) | **Ajuste deslizante holgado:** mantiene el tubo vertical y permite extracción axial sin atasco. |
| **Centrado accesorio en `Base for T`** | `Ø20,74 mm` (resalte) / `Ø28,74 mm` (base) | `~Ø21,3 mm` (ID boca) / `~Ø27–28 mm` (OD boca) | `[POR COMPLETAR: Ø real accesorio]` | `~0,56 mm` holgura radial en centrado | **Guiado con antirotación:** el resalte de `13 mm` centra la boca y los pines de `8,95 mm` (`28,5 mm` de altura) restringen el giro durante la inserción. |
| **Cavidad interior del `Gripper`** | `Ø21,64 mm` (`R10,82`) | `Ø21,34 mm` (OD tubo) | `[POR COMPLETAR: Ø real cavidad impresa]` | `+0,30 mm` diametral (`+0,15 mm`/lado) | **Asiento concéntrico:** abraza el tubo sin deformarlo una vez alojado. |
| **Boca de entrada del `Gripper`** | `18,51 mm` | `Ø21,34 mm` (OD tubo) | `[POR COMPLETAR: abertura real impresa]` | `-2,83 mm` interferencia (`~1,42 mm`/lado) | **Retención elástica (*snap-fit*):** las paredes de `2,00 mm` flectan al entrar el tubo y lo retienen mecánicamente durante el traslado. |

**Análisis de sujeción del `Gripper`:**
- **Principio de agarre:** el efector final opera como una pinza elástica pasiva tipo "C" (*snap-fit*) de `18 mm` de altura de contacto. La boca de `18,51 mm` genera una interferencia de `2,83 mm` respecto al tubo de `Ø21,34 mm`, obligando a las paredes de `2,00 mm` de espesor a abrirse elásticamente al acoplar y cerrarse alrededor del tubo al quedar sentado en la cavidad de `Ø21,64 mm`.
- **Resistencia estructural y montaje:** el nervio trasero de `7,25 mm` y los radios de acuerdo `R5` en la transición a la base de `10 mm` refuerzan la zona de mayor momento flector durante el acople y la inserción. Los dos orificios pasantes de `Ø5,8 mm` con avellanado `Ø9,75 mm` permiten fijación rígida con tornillos M5 a la placa adaptadora de la brida del Motoman MH6.
- **Correspondencia con simulación:** en `RoboDK/proyecto_v2.py` este enganche mecánico se modela mediante `tool.AttachClosest()` y `tool.DetachAll(frame)` con pausas de estabilización de `0,5 s`. En un futuro despliegue físico deberá validarse la fatiga del polímero tras ciclos repetidos y la fuerza axial máxima de retención sin deslizamiento.

#### 4.2.3 Validación del parámetro de encaje `d = 18.0 mm`

- **Relación con la geometría de piezas y código:** en `proyecto_v2.py`, la subrutina `encajar()` ejecuta un desplazamiento lineal en el eje Z de la herramienta igual a `200.0 + d mm` (con `D_INICIAL = 18.0 mm`, tras haber levantado `Z_LEVANTAR = -200.0 mm`).
- **Coherencia dimensional:** el valor inicial `d = 18.0 mm` es consistente con la profundidad típica de campana de los accesorios comerciales de PVC de 1/2" (`~16–19 mm`), con la altura útil de la mordaza del `Gripper` (`18 mm`) y con la profundidad del collarín de `Base_Pipe` (`16,8 mm`).
- **Ajuste en operación:** dado que las uniones son desmontables (sin adhesivo) y presentan tolerancias propias tanto del PVC comercial como de la contracción en impresión 3D FDM, el parámetro `d` se expone en el HMI (`HMI_D`) para calibrar en vivo la profundidad exacta de encaje sin sobrecargar los soportes `Base for T` ni la muñeca del robot.

### 4.3 Modelos CAD y fabricación física (Impresión 3D)

Para sustituir la ausencia del robot auxiliar Pincher P3 y garantizar repetibilidad durante el *pick & place* e inserción de piezas de **PVC de 1/2"**, se diseñaron tres componentes en CAD (`.step`) y se fabricaron físicamente mediante impresión 3D (en tonos blanco y lila, en armonía con la interfaz HMI):

| Componente | Función en la Estación 3 | Archivo CAD (`.step`) | Evidencia física |
| :--- | :--- | :--- | :--- |
| **Base de la receta (`Base for T`)** | Sostener y alinear la pieza base de la receta (T / unión / codo) durante el encaje de tubos. | `CAD/Base for T.step` | `Images/resultado_baseT.jpeg` |
| **Base de los tubos (`Base for pipe`)** | Mantener los tramos de tubo de PVC de 1/2" en posición fija y repetible para la toma (*pick*). | `CAD/Base for pipe.step` | `Images/resultado_pipe.jpeg` |
| **Efector final (`Gripper`)** | Sujetar y trasladar los tramos de tubo desde la base de alimentación hasta los targets de ensamble. | `CAD/Gripper.step` | `Images/resultado_gripper.jpeg` |

#### Base de la receta (`Base for T.step`)

![Resultado físico de la base de la receta](Images/resultado_baseT.jpeg)

- **Propósito:** Fijar y orientar el accesorio base de la receta sobre la mesa de trabajo para absorber los esfuerzos de inserción axial del Motoman MH6.
- **Detalles de diseño y fabricación:** `[POR COMPLETAR: dimensiones principales, material de impresión, relleno %, tiempo de impresión y ajuste observado con el accesorio de PVC de 1/2"]`.

#### Base de los tubos (`Base for pipe.step`)

![Resultado físico de la base de los tubos](Images/resultado_pipe.jpeg)

- **Propósito:** Posicionar los tramos de tubería de PVC de 1/2" en el punto de recogida (`Target 2`), garantizando concentricidad y extracción sin atascos.
- **Detalles de diseño y fabricación:** `[POR COMPLETAR: dimensiones principales, material de impresión, relleno %, tiempo de impresión y estabilidad observada durante las pruebas]`.

#### Efector final (`Gripper.step`)

![Resultado físico del gripper](Images/resultado_gripper.jpeg)

- **Propósito:** Interfaz mecánica diseñada para montarse en la brida del Yaskawa Motoman MH6 y sujetar/liberar los tramos de tubo durante las rutinas de ensamblaje.
- **Detalles de diseño y fabricación:** `[POR COMPLETAR: mecanismo de accionamiento/sujeción, acople a la brida del MH6, material, relleno % y pruebas manuales de agarre]`.

---

## 5. Pruebas y resultados

### 5.1 Matriz de pruebas funcionales — Simulación Estación 3 (Yaskawa Motoman MH6)

> **Nota:** Todas las pruebas funcionales corresponden al entorno de **simulación completa en RoboDK integrado con el HMI (`panel_grap_hmi.py`)**, dado que no hubo acceso al robot físico por ausencia del laboratorista.

| ID | Descripción | Condición inicial | Entrada | Resultado esperado | Resultado obtenido | Estado | Evidencia |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| `PR-01` | `START` sin rutina | `IDLE=1`, `READY=1`, `R1=0`, `R2=0` | Pulso `START` (400 ms) | Robot no se mueve; aviso en log; `DONE=0`, `READY=1`. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-02` | Rutina 1 (T y dos tubos) | `READY=1`, `R1=1`, `R2=0` | Pulso `START` | Coloca tubo en `Target izq` y `Target der`, vuelve a `Home`, `DONE=1`. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-03` | Rutina 2 (Unión) | `READY=1`, `R1=0`, `R2=1` | Pulso `START` | Coloca tubo en `Target arriba`, vuelve a `Home`, `DONE=1`. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-04` | Rutina 3 (Codo izq.) | `READY=1`, `R1=1`, `R2=1` | Pulso `START` | Coloca tubo en `Target izq`, vuelve a `Home`, `DONE=1`. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-05` | `STOP` en movimiento | Rutina 1 en curso (`RUN=1`) | Activar `STOP` | Freno inmediato (`robot.Stop()`), `FAULT=1`, `WAIT=1`, pieza no se suelta. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-06` | `START` sin `RESET` | `STOP` liberado, `paro_activo=True` | Pulso `START` | `START` ignorado; aviso en log (*requiere RESET*). | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-07` | Recuperación con `HOME` | `STOP` liberado, `paro_activo=True` | Pulso `HOME` | Va a `Home`; mantiene `FAULT=1` hasta `RESET`. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-08` | `RESET` + `START` | `STOP` liberado, `paro_activo=True` | `RESET`, luego `START` | Limpia `FAULT`/`DONE`, activa `READY=1`, ejecuta rutina completa. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-09` | Cambio de `d` en vivo | `READY=1`, `d=18.0` | Cambiar `d` y `Aplicar d` | `encajar()` usa el nuevo valor `200 + d` mm. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |
| `PR-10` | Cierre ordenado HMI | Programa corriendo | *Terminar programa principal* | `HMI_SALIR=1`, termina limpiamente, estado *Programa detenido*. | `[POR COMPLETAR]` | Pendiente | `[POR COMPLETAR]` |

### 5.2 Indicadores de desempeño de la Estación 3 (Manual vs. Simulación automatizada)

| Indicador | Meta declarada | Resultado manual | Resultado en simulación (Estación 3) | Observaciones |
| :--- | :---: | :---: | :---: | :--- |
| Éxito de recogida/colocación (*pick & place*) | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| Éxito de ensamblaje (Rutinas 1, 2 y 3) | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| Tiempo de ciclo por rutina (s) | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| Consistencia geométrica / repetibilidad | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |
| Disponibilidad de la estación | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` | `[POR COMPLETAR]` |

- **Fallas encontradas y análisis:** `[POR COMPLETAR: documentar incidencias encontradas durante la simulación en RoboDK y pruebas de ajuste de los soportes impresos en 3D]`.

---

## 6. Vídeos y evidencias

- **Enlace al vídeo final:** `[POR COMPLETAR: enlace de YouTube / Drive — incluir introducción institucional de LabSIR]`.
- **Guion del vídeo:**
  1. Introducción institucional de LabSIR y presentación de los integrantes del equipo.
  2. Contexto de la Estación 3 dentro de la línea y aclaración del alcance (simulación completa del Motoman MH6 + HMI sin PhantomX Pincher P3 ni despliegue en robot real por ausencia del laboratorista).
  3. Presentación del diseño CAD y los componentes impresos en 3D (`Base for T`, `Base for pipe`, `Gripper`).
  4. Demostración en vivo de la simulación en RoboDK + HMI (`panel_grap_hmi.py`): diseño visual blanco/lila, selección de rutinas, ejecución completa, paro `STOP` en movimiento, recuperación con `HOME`/`RESET` y ajuste en vivo de `d`.
  5. Conclusiones y trabajo futuro.
- **Imágenes ya incluidas en `Images/`:**
  - `hmi.png`, `frames.png`, `robodk_frames_targets.png`
  - `resultado_baseT.jpeg`, `resultado_pipe.jpeg`, `resultado_gripper.jpeg`
  - `te_icon.png`, `codo_icon.png`, `union_icon.png`

---

## 7. Responsables y bitácora

### 7.1 Matriz de responsabilidades (Estación 3)

| Integrante | Rol principal | Evidencia verificable | Estado |
| :--- | :--- | :--- | :---: |
| Diego A. Barragan M. | Documentación, modelado y control de robots | Modelos, planos e impresion | FINALIZADO |
| Julieth M. Rojas C. | Programación, simulación y control de robots | Codigo y Video Simulacion | FINALIZADO |
| Isaac Jordán Oviedo | Asistente | FINALIZADO |
| Felipe Vargas  |Asistencia | | FINALIZADO |

### 7.2 Bitácora cronológica

| Fecha | Autor | Cambio / Actividad | Aporte al proyecto | Lecciones aprendidas |
| :--- | :--- | :--- | :--- | :--- |
| `[POR COMPLETAR]` | `[POR COMPLETAR]` | Migración de script base a control por E/S simuladas y HMI externo en `tkinter`. | Separación de interfaz y lógica; vigilancia de `STOP` en movimiento. | `getDI()`/`getParam()` devuelven texto; es obligatorio convertir a número (`a_bit`) para no evaluar `"0"` como verdadero. |
| `[POR COMPLETAR]` | `[POR COMPLETAR]` | Búsqueda de targets restringida por frame padre (`Mesa` y `Pieza`). | Resolvió ambigüedad entre los dos `Target 2` de la estación. | En RoboDK conviene buscar targets en `frame.Childs()` cuando hay nombres repetidos. |
| `[POR COMPLETAR]` | `[POR COMPLETAR]` | Reajuste de alcance sin PhantomX Pincher P3 y sin acceso a robot real. | Se definieron *fixtures* fijos y se completó la validación integral en simulación RoboDK + HMI ante la falta de respuesta del equipo de P3 y la ausencia del laboratorista. | Documentar tempranamente dependencias externas permite mantener un entregable funcional y verificable. |
| `[POR COMPLETAR]` | `[POR COMPLETAR]` | Diseño CAD (`.step`), impresión 3D y rediseño estético del HMI. | Validación física de `Base for T`, `Base for pipe` y `Gripper`, y creación de una HMI clara y estéticamente coherente (blanco y lila). | Una interfaz intuitiva con retroalimentación visual clara reduce errores de operación. |

---


