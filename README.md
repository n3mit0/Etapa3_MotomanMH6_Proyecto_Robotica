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
