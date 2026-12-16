# Estación 3 — Yaskawa Motoman MH6 (Proyecto Robótica Industrial / LabSIR)

Documentación técnica de la **Estación 3** de la línea de producción automatizada del curso de Robótica Industrial (**LabSIR**). Esta estación opera con un robot industrial **Yaskawa Motoman MH6** simulado en **RoboDK** mediante la API de Python, junto con una interfaz humano-máquina (**HMI**) externa desarrollada en `tkinter`.

> **Estado general del desarrollo:**
> - **Implementado (pendiente de registro de pruebas en laboratorio):** lógica de control en `RoboDK/proyecto_v2.py`, simulación de E/S por parámetros de estación e interfaz gráfica en `HMI/panel_grap_hmi.py`.
> - **Propuesto (pendiente de implementar):** protocolo completo de coordinación digital entre estaciones (solicitud de entrega, confirmación de recepción, transferencia, acuse y liberación de zona).
> - **Alcance respecto al robot auxiliar Phantom P3:** no fue posible establecer comunicación con el equipo responsable del robot auxiliar **Phantom P3** asignado a esta estación. Por ello, se implementó únicamente la operación del **Yaskawa Motoman MH6**, manteniendo fija la posición de la pieza base (T, unión o codo) en el puesto de trabajo.

---

## 1. Documento técnico

**Archivos de respaldo en el repositorio:** `README.md`, `RoboDK/proyecto_v2.py`, `HMI/panel_grap_hmi.py`, `docs/img/robodk_estacion.png` *(pendiente)*.

### 1.1 Problema y receta global de la línea
La línea de producción integra múltiples estaciones robotizadas (**ABB** en RobotStudio, **Yaskawa** en RoboDK, **Epson** en EPSON RC+, robots auxiliares **Pincher/Phantom**, sistema de visión y HMI) para el ensamble de accesorios de tubería según tres recetas globales:
1. **Receta 1 — T y dos tubos.**
2. **Receta 2 — Unión.**
3. **Receta 3 — Codo.**

La **Estación 3 (Yaskawa Motoman MH6)** ejecuta la etapa de toma (*pick*) de piezas mediante ventosas desde un punto de agarre fijo y su inserción/encaje (*place*) en el destino correspondiente sobre la pieza fija:

| Código (`R2 R1`) | Valor `rutina = R1 \| (R2 << 1)` | Nombre en código (`NOMBRES_RUTINAS`) | Comportamiento **real** en `RoboDK/proyecto_v2.py` |
| :---: | :---: | :--- | :--- |
| `0 0` | `0` | Ninguna | `START` se ignora y se registra aviso en el log. |
| `0 1` | `1` | T y dos tubos | Coloca pieza en `Target izq`, luego coloca pieza en `Target der` y regresa a `Home`. |
| `1 0` | `2` | Unión | Coloca pieza en `Target arriba` y regresa a `Home` *(las líneas de `izq`/`der` están comentadas en el código)*. |
| `1 1` | `3` | Codo con ajuste a la izquierda | Coloca pieza en `Target izq` y regresa a `Home`. |

### 1.2 Arquitectura y equipos
- **Robot principal:** Yaskawa Motoman MH6 (simulado en RoboDK).
- **Controlador físico (para despliegue real):** `[POR COMPLETAR: modelo de controlador Yaskawa del laboratorio LabSIR, ej. DX100/FS100, y responsable]`.
- **Robot auxiliar previsto:** Phantom P3 *(no integrado por falta de comunicación con el equipo responsable; puesto de pieza asumido fijo)*.
- **Software:** RoboDK, Python 3.10+ (`robodk`, `tkinter`).
- **Herramienta (efector final):** Gripper de ventosas identificado en RoboDK como `Ventosas` (simulación de agarre mediante `tool.AttachClosest()` y liberación mediante `tool.DetachAll(frame)`).

### 1.3 Distribución en planta
`[POR COMPLETAR: insertar plano/esquema de distribución en planta de la celda LabSIR y dimensiones de la mesa de trabajo — responsable: equipo Estación 3]`.

### 1.4 Sistemas de referencia (Frames y Targets)
Para evitar ambigüedad (existe otro target llamado `Target 2` dentro de `Pieza`), el programa busca cada target **únicamente entre los hijos directos** de su frame padre:

| Frame padre | Ítem | Tipo | Función en la estación |
| :--- | :--- | :--- | :--- |
| Estación | `Mesa` | Frame | Marco de referencia principal de la estación (`robot.setPoseFrame(frame)`). |
| `Mesa` | `Home` | Target | Posición segura de reposo y tránsito entre operaciones. |
| `Mesa` | `Target 2` | Target | Punto de aproximación para agarre de material. |
| `Mesa` | `Pieza` | Frame | Sub-frame hijo directo de `Mesa` donde se ubican los destinos de ensamble. |
| `Pieza` | `Target izq` | Target | Destino de encaje izquierdo (usado en rutinas 1 y 3). |
| `Pieza` | `Target der` | Target | Destino de encaje derecho (usado en rutina 1). |
| `Pieza` | `Target arriba` | Target | Destino de encaje superior (usado en rutina 2). |

**Parámetros geométricos y de movimiento (`RoboDK/proyecto_v2.py`):**
- Desplazamientos relativos sobre el **eje Z de la herramienta (`Ventosas`)**:
  - Bajada para agarre: `Z_AGARRE = +50.0 mm` (y subida `-50.0 mm`).
  - Levantamiento/retirada: `Z_LEVANTAR = -200.0 mm`.
  - Encaje: `200.0 + d` mm, con `D_INICIAL = 18.0 mm` (modificable en vivo desde el HMI mediante el parámetro `HMI_D`).
- Velocidad lineal: `300 mm/s`. Blending/rounding: `5 mm`.

### 1.5 Medidas de seguridad
> **ADVERTENCIA CRÍTICA:** El botón **STOP** implementado por software en el HMI (`panel_grap_hmi.py`) y la interrupción por `DI_STOP` en Python **NO reemplazan bajo ninguna circunstancia el paro de emergencia físico (E-Stop cableado)** del controlador del robot. La seguridad de personas y equipos en operación real depende exclusivamente del circuito físico de paro de emergencia, cortinas de luz, cerramientos y enclavamientos certificados del controlador.

Medidas aplicadas y recomendadas:
- **En simulación (RoboDK):** verificación previa de colisiones y singularidades antes de exportar o ejecutar en robot real; velocidad moderada (`300 mm/s`) y opción `STOP_EN_MOVIMIENTO = True` para frenado inmediato mediante `robot.Stop()`.
- **En operación real (LabSIR):**
  - Ejecutar primeras pruebas en modo **TEACH** a velocidad reducida (`<= 250 mm/s`) con hombre muerto (*deadman switch*) activo.
  - Respetar el perímetro de seguridad y zonas de trabajo exclusivas del robot.
  - `[POR COMPLETAR: protocolo específico de seguridad, permisos de acceso y verificación de E-Stop físico del laboratorio LabSIR — responsable: equipo Estación 3 / monitor de laboratorio]`.

---

## 2. Diagramas de flujo

**Archivos de respaldo en el repositorio:** `docs/diagramas.md` (contiene todos los diagramas en detalle).

### 2.1 Arquitectura del sistema (implementado)
```mermaid
flowchart LR
    subgraph PC["PC de Operación / Simulación"]
        HMI["HMI externo<br/>HMI/panel_grap_hmi.py (tkinter)"]
        PARAMS["Parámetros de estación RoboDK<br/>DI_* / DO_* / HMI_*"]
        PROG["Programa principal<br/>RoboDK/proyecto_v2.py"]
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
