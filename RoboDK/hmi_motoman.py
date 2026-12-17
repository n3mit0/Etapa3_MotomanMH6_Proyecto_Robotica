# -*- coding: utf-8 -*-
"""
hmi_motoman.py
HMI (tkinter) de la estación 3 (Yaskawa Motoman MH6) de la línea de PVC.

Se comunica con proyecto_v2.py a través de los parámetros de la estación de
RoboDK (los mismos nombres que usa ese script):

    HMI -> robot :  DI_START, DI_STOP, DI_RESET, DI_HOME, DI_R1, DI_R2,
                    HMI_D, HMI_SALIR
    robot -> HMI :  DO_IDLE, DO_READY, DO_RUN, DO_WAIT, DO_FAULT, DO_DONE,
                    HMI_ESTADO, HMI_PROGRESO, HMI_LOG

Uso:
    1) Abre la estación en RoboDK (en modo simulación).
    2) Ejecuta proyecto_v2.py (queda en bucle esperando órdenes).
    3) Ejecuta este archivo:  python hmi_motoman.py

Las estaciones 1, 2 y 4 están SIMULADAS con botones, para probar el protocolo
de coordinación (KIT_LISTO -> ENSAMBLE_LISTO -> acuse) sin depender del otro grupo.
Todo evento queda en hmi_registro.csv (junto a este archivo).
"""

import csv
import os
import time
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk
from tkinter.scrolledtext import ScrolledText

from robodk.robolink import Robolink

# =============================================================================
# CONFIGURACIÓN (debe coincidir con proyecto_v2.py)
# =============================================================================
ENTRADAS = ("START", "STOP", "RESET", "HOME", "R1", "R2")
SALIDAS = ("IDLE", "READY", "RUN", "WAIT", "FAULT", "DONE")

PARAM_ESTADO = "HMI_ESTADO"
PARAM_LOG = "HMI_LOG"
PARAM_PROGRESO = "HMI_PROGRESO"
PARAM_D = "HMI_D"
PARAM_SALIR = "HMI_SALIR"

# Receta de la línea -> número de rutina del script (R1 + 2*R2)
#   E1 Ensamble lineal (unión)       -> rutina 2
#   E2 Ensamble en L (codo)          -> rutina 3
#   E3 Ensamble en T (T y dos tubos) -> rutina 1
#   C0 Clasificación: el script del Motoman no tiene rutina de transferencia
RECETAS = {"C0": 0, "E1": 2, "E2": 3, "E3": 1}
DESCRIPCION = {
    "C0": "Lote clasificado (sin inserción)",
    "E1": "Ensamble lineal: unión",
    "E2": "Ensamble en L: codo",
    "E3": "Ensamble en T: T y dos tubos",
}

COLORES = {
    "IDLE": "#9aa0a6",
    "READY": "#1e88e5",
    "RUN": "#43a047",
    "WAIT": "#fb8c00",
    "FAULT": "#e53935",
    "DONE": "#8e24aa",
}
LED_APAGADO = "#d9dde1"

POLL_MS = 200      # periodo de lectura de RoboDK
PULSO_MS = 300     # duración del pulso de START / HOME / RESET
CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hmi_registro.csv")


def a_bit(valor) -> int:
    """Convierte lo que devuelve getParam() a 0/1 (igual que en proyecto_v2.py)."""
    if valor is None:
        return 0
    texto = str(valor).strip()
    if not texto:
        return 0
    try:
        return 1 if float(texto) != 0.0 else 0
    except ValueError:
        return 0


# =============================================================================
# ENLACE CON ROBODK
# =============================================================================
class EnlaceRoboDK:
    """Envuelve Robolink: si RoboDK no responde, no revienta la ventana."""

    def __init__(self):
        self.rdk = None
        self.ok = False

    def conectar(self) -> bool:
        try:
            self.rdk = Robolink()
            self.ok = True
        except Exception:
            self.rdk = None
            self.ok = False
        return self.ok

    def get(self, nombre):
        if not self.ok:
            return None
        try:
            return self.rdk.getParam(nombre)
        except Exception:
            self.ok = False
            return None

    def set(self, nombre, valor) -> bool:
        if not self.ok:
            return False
        try:
            self.rdk.setParam(nombre, valor)
            return True
        except Exception:
            self.ok = False
            return False


# =============================================================================
# HMI
# =============================================================================
class HMI:
    def __init__(self, root: tk.Tk):
        self.root = root
        root.title("HMI Línea PVC  |  Estación 3: Yaskawa Motoman MH6")
        root.geometry("1200x800")
        root.minsize(1100, 740)

        self.link = EnlaceRoboDK()
        self.link.conectar()

        # --- estado interno ---------------------------------------------------
        self.stop_activo = False          # STOP enclavado (como una seta de emergencia)
        self.kit_listo = False            # señal simulada de la estación 2
        self.ensamble_pendiente = False   # ENSAMBLE_LISTO esperando acuse de la estación 4
        self.prev = {n: 0 for n in SALIDAS}
        self.primera_lectura = True
        self.t_inicio = None
        self.receta_en_curso = ""
        self.ultimo_log = None
        self.tiempos = []
        self.cont = {k: 0 for k in
                     ("detectadas", "clasificadas", "orientadas",
                      "ensambladas", "aceptadas", "rechazadas")}

        self._construir_ui()
        self._leer_d_inicial()
        self.registrar("HMI", "HMI iniciada",
                       "RoboDK conectado" if self.link.ok else "RoboDK sin conexión")
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar)
        self.root.after(POLL_MS, self.ciclo_lectura)

    # -------------------------------------------------------------------------
    # Construcción de la interfaz
    # -------------------------------------------------------------------------
    def _construir_ui(self):
        estilo = ttk.Style()
        try:
            estilo.theme_use("clam")
        except tk.TclError:
            pass
        estilo.configure("Titulo.TLabel", font=("Segoe UI", 15, "bold"))
        estilo.configure("Grande.TButton", font=("Segoe UI", 12, "bold"), padding=8)

        raiz = ttk.Frame(self.root, padding=8)
        raiz.pack(fill="both", expand=True)
        raiz.columnconfigure(0, weight=1)
        raiz.rowconfigure(3, weight=1)

        # ---- Encabezado ------------------------------------------------------
        enc = ttk.Frame(raiz)
        enc.grid(row=0, column=0, sticky="ew")
        enc.columnconfigure(1, weight=1)
        ttk.Label(enc, text="Proyecto Final – Robótica Industrial | Clasificación y "
                            "Ensamblaje de Tuberías de PVC", style="Titulo.TLabel"
                  ).grid(row=0, column=0, columnspan=2, sticky="w")

        self.lbl_conexion = tk.Label(enc, text="", font=("Segoe UI", 10, "bold"),
                                     fg="white", padx=8, pady=2)
        self.lbl_conexion.grid(row=0, column=2, sticky="e")
        self.lbl_reloj = ttk.Label(enc, text="")
        self.lbl_reloj.grid(row=0, column=3, sticky="e", padx=(10, 0))

        # ---- Modo, receta, responsable, d ------------------------------------
        cfg = ttk.LabelFrame(raiz, text="Modo y receta", padding=6)
        cfg.grid(row=1, column=0, sticky="ew", pady=(6, 4))

        self.var_modo = tk.StringVar(value="E")
        ttk.Label(cfg, text="Modo:").grid(row=0, column=0, padx=(0, 4))
        ttk.Radiobutton(cfg, text="C (clasificación)", variable=self.var_modo,
                        value="C", command=self._cambiar_modo).grid(row=0, column=1)
        ttk.Radiobutton(cfg, text="E (ensamblaje)", variable=self.var_modo,
                        value="E", command=self._cambiar_modo).grid(row=0, column=2, padx=(6, 14))

        ttk.Label(cfg, text="Receta:").grid(row=0, column=3, padx=(0, 4))
        self.var_receta = tk.StringVar(value="E1")
        self.cmb_receta = ttk.Combobox(cfg, textvariable=self.var_receta, width=6,
                                       state="readonly", values=("E1", "E2", "E3"))
        self.cmb_receta.grid(row=0, column=4)
        self.cmb_receta.bind("<<ComboboxSelected>>", lambda e: self._actualizar_receta())
        self.lbl_receta = ttk.Label(cfg, text="")
        self.lbl_receta.grid(row=0, column=5, padx=8, sticky="w")

        ttk.Label(cfg, text="d (mm):").grid(row=0, column=6, padx=(14, 4))
        self.var_d = tk.DoubleVar(value=18.0)
        self.spn_d = ttk.Spinbox(cfg, from_=0, to=60, increment=0.5, width=6,
                                 textvariable=self.var_d)
        self.spn_d.grid(row=0, column=7)
        self.spn_d.bind("<Return>", lambda e: self.aplicar_d())
        ttk.Button(cfg, text="Aplicar", command=self.aplicar_d).grid(row=0, column=8, padx=4)

        ttk.Label(cfg, text="Responsable est. 3:").grid(row=0, column=9, padx=(14, 4))
        self.var_resp = tk.StringVar(value="Equipo Motoman MH6")
        ttk.Entry(cfg, textvariable=self.var_resp, width=22).grid(row=0, column=10)
        self._actualizar_receta()

        # ---- Tarjetas de estaciones -----------------------------------------
        est = ttk.Frame(raiz)
        est.grid(row=2, column=0, sticky="ew", pady=4)
        for c in range(4):
            est.columnconfigure(c, weight=1, uniform="est")
        self.est_vars = {}
        self._tarjeta_sim(est, 0, 1, "1 · Clasificación", "ABB Caín + P1")
        self._tarjeta_sim(est, 1, 2, "2 · Orientación", "Epson Junior + P2")
        self._tarjeta_real(est, 2)
        self._tarjeta_sim(est, 3, 4, "4 · Verificación", "ABB Abel + P4")

        # ---- Zona inferior: control / coordinación / contadores / alarmas ----
        inf = ttk.Frame(raiz)
        inf.grid(row=3, column=0, sticky="nsew")
        inf.columnconfigure(0, weight=2)
        inf.columnconfigure(1, weight=2)
        inf.columnconfigure(2, weight=3)
        inf.rowconfigure(0, weight=1)

        izq = ttk.Frame(inf)
        izq.grid(row=0, column=0, sticky="nsew", padx=(0, 4))
        self._panel_control(izq)
        self._panel_coordinacion(izq)

        cen = ttk.Frame(inf)
        cen.grid(row=0, column=1, sticky="nsew", padx=4)
        self._panel_contadores(cen)
        self._panel_alarmas(cen)

        der = ttk.LabelFrame(inf, text="Registro del controlador (HMI_LOG)", padding=4)
        der.grid(row=0, column=2, sticky="nsew", padx=(4, 0))
        der.rowconfigure(0, weight=1)
        der.columnconfigure(0, weight=1)
        self.txt_log = ScrolledText(der, height=10, state="disabled",
                                    font=("Consolas", 9), wrap="word")
        self.txt_log.grid(row=0, column=0, sticky="nsew")

    def _tarjeta_real(self, padre, col):
        marco = ttk.LabelFrame(padre, text="3 · Ensamble  (REAL)  Motoman MH6 + P3", padding=6)
        marco.grid(row=0, column=col, sticky="nsew", padx=3)
        self.lbl_est3 = tk.Label(marco, text="IDLE", font=("Segoe UI", 20, "bold"),
                                 fg="white", bg=COLORES["IDLE"], pady=6)
        self.lbl_est3.pack(fill="x")

        fila = ttk.Frame(marco)
        fila.pack(fill="x", pady=4)
        self.leds = {}
        for i, n in enumerate(SALIDAS):
            lbl = tk.Label(fila, text=n, font=("Segoe UI", 7, "bold"), width=6,
                           bg=LED_APAGADO, fg="#444")
            lbl.grid(row=0, column=i, padx=1)
            self.leds[n] = lbl

        self.lbl_estado_txt = ttk.Label(marco, text="—", wraplength=250)
        self.lbl_estado_txt.pack(fill="x")
        self.barra = ttk.Progressbar(marco, maximum=100)
        self.barra.pack(fill="x", pady=(4, 0))
        self.lbl_prog = ttk.Label(marco, text="0 %")
        self.lbl_prog.pack(anchor="e")

    def _tarjeta_sim(self, padre, col, num, titulo, robots):
        marco = ttk.LabelFrame(padre, text=f"{titulo}  (simulada)\n{robots}", padding=6)
        marco.grid(row=0, column=col, sticky="nsew", padx=3)
        var = tk.StringVar(value="READY")
        self.est_vars[num] = var
        lbl = tk.Label(marco, textvariable=var, font=("Segoe UI", 16, "bold"),
                       fg="white", bg=COLORES["READY"], pady=4)
        lbl.pack(fill="x")
        var.trace_add("write", lambda *a, v=var, l=lbl: l.config(
            bg=COLORES.get(v.get(), "#777")))
        ttk.Combobox(marco, textvariable=var, values=SALIDAS, state="readonly",
                     width=8).pack(pady=3)

        if num == 1:
            ttk.Button(marco, text="Clasificar pieza (+1)",
                       command=self.sim_clasificar).pack(fill="x", pady=2)
        elif num == 2:
            ttk.Button(marco, text="Entregar KIT_LISTO →",
                       command=self.sim_kit_listo).pack(fill="x", pady=2)
        else:
            fila = ttk.Frame(marco)
            fila.pack(fill="x", pady=2)
            ttk.Button(fila, text="APROBADO (acuse)",
                       command=lambda: self.sim_verificar(True)).pack(side="left", expand=True, fill="x")
            ttk.Button(fila, text="RECHAZADO",
                       command=lambda: self.sim_verificar(False)).pack(side="left", expand=True, fill="x")

    def _panel_control(self, padre):
        ctl = ttk.LabelFrame(padre, text="Órdenes", padding=6)
        ctl.pack(fill="x")
        for c in range(2):
            ctl.columnconfigure(c, weight=1)
        ttk.Button(ctl, text="▶ START", style="Grande.TButton",
                   command=self.iniciar).grid(row=0, column=0, sticky="ew", padx=2, pady=2)
        self.btn_stop = tk.Button(ctl, text="■ STOP", font=("Segoe UI", 12, "bold"),
                                  bg="#e53935", fg="white", activebackground="#b71c1c",
                                  command=self.alternar_stop)
        self.btn_stop.grid(row=0, column=1, sticky="ew", padx=2, pady=2, ipady=6)
        ttk.Button(ctl, text="↺ RESET", style="Grande.TButton",
                   command=self.reset).grid(row=1, column=0, sticky="ew", padx=2, pady=2)
        ttk.Button(ctl, text="⌂ HOME", style="Grande.TButton",
                   command=self.home).grid(row=1, column=1, sticky="ew", padx=2, pady=2)
        ttk.Button(ctl, text="Terminar programa de control",
                   command=self.terminar_control).grid(row=2, column=0, columnspan=2,
                                                       sticky="ew", padx=2, pady=(6, 2))

    def _panel_coordinacion(self, padre):
        co = ttk.LabelFrame(padre, text="Coordinación con otras estaciones", padding=6)
        co.pack(fill="x", pady=(6, 0))
        self.var_coord = tk.BooleanVar(value=True)
        self.var_zona = tk.BooleanVar(value=True)
        ttk.Checkbutton(co, text="Exigir protocolo de transferencia antes de START",
                        variable=self.var_coord).pack(anchor="w")
        ttk.Checkbutton(co, text="Zona de inserción habilitada (Pincher P3 retirado)",
                        variable=self.var_zona).pack(anchor="w")
        self.lbl_kit = ttk.Label(co, text="")
        self.lbl_kit.pack(anchor="w", pady=(4, 0))
        self.lbl_ens = ttk.Label(co, text="")
        self.lbl_ens.pack(anchor="w")
        self._refrescar_banderas()

    def _panel_contadores(self, padre):
        cn = ttk.LabelFrame(padre, text="Contadores y tiempos de ciclo", padding=6)
        cn.pack(fill="x")
        self.lbl_cont = {}
        nombres = [("detectadas", "Detectadas"), ("clasificadas", "Clasificadas"),
                   ("orientadas", "Orientadas"), ("ensambladas", "Ensambladas"),
                   ("aceptadas", "Aceptadas"), ("rechazadas", "Rechazadas")]
        for i, (k, txt) in enumerate(nombres):
            f = ttk.Frame(cn)
            f.grid(row=i // 3, column=i % 3, padx=6, pady=2)
            ttk.Label(f, text=txt, font=("Segoe UI", 8)).pack()
            lbl = ttk.Label(f, text="0", font=("Segoe UI", 16, "bold"))
            lbl.pack()
            self.lbl_cont[k] = lbl
        self.lbl_tiempos = ttk.Label(cn, text="Último ciclo: —   |   Promedio: —   |   Ciclos: 0")
        self.lbl_tiempos.grid(row=2, column=0, columnspan=3, pady=(6, 0))
        ttk.Button(cn, text="Poner contadores en cero",
                   command=self.reiniciar_contadores).grid(row=3, column=0, columnspan=3,
                                                           pady=(4, 0))

    def _panel_alarmas(self, padre):
        al = ttk.LabelFrame(padre, text="Alarmas y eventos", padding=4)
        al.pack(fill="both", expand=True, pady=(6, 0))
        al.rowconfigure(0, weight=1)
        al.columnconfigure(0, weight=1)
        self.lst_alarmas = tk.Listbox(al, height=6, font=("Consolas", 9),
                                      activestyle="none")
        self.lst_alarmas.grid(row=0, column=0, sticky="nsew")
        sb = ttk.Scrollbar(al, command=self.lst_alarmas.yview)
        sb.grid(row=0, column=1, sticky="ns")
        self.lst_alarmas.config(yscrollcommand=sb.set)

    # -------------------------------------------------------------------------
    # Utilidades
    # -------------------------------------------------------------------------
    def registrar(self, tipo, detalle, valor=""):
        nuevo = not os.path.exists(CSV_PATH)
        try:
            with open(CSV_PATH, "a", newline="", encoding="utf-8-sig") as f:
                w = csv.writer(f)
                if nuevo:
                    w.writerow(["fecha_hora", "tipo", "detalle", "valor", "receta", "responsable"])
                w.writerow([datetime.now().isoformat(timespec="seconds"), tipo, detalle,
                            valor, self.var_receta.get(), self.var_resp.get()])
        except OSError:
            pass  # si el CSV está abierto en Excel, no se rompe la HMI

    def alarma(self, mensaje, critica=True):
        hora = datetime.now().strftime("%H:%M:%S")
        self.lst_alarmas.insert(0, f"[{hora}] {mensaje}")
        self.lst_alarmas.itemconfig(0, fg="#c62828" if critica else "#1565c0")
        self.registrar("ALARMA" if critica else "EVENTO", mensaje)

    def pulso(self, nombre):
        """Sube DI_<nombre> a 1 y lo baja después (el script detecta el flanco)."""
        if not self.link.set(f"DI_{nombre}", 1):
            self.alarma("Sin conexión con RoboDK: orden no enviada.")
            return
        self.root.after(PULSO_MS, lambda: self.link.set(f"DI_{nombre}", 0))

    def _refrescar_banderas(self):
        self.lbl_kit.config(text="KIT_LISTO (est. 2):  " + ("✔ recibido" if self.kit_listo else "✘ pendiente"))
        self.lbl_ens.config(text="ENSAMBLE_LISTO → est. 4:  " +
                            ("⏳ esperando acuse" if self.ensamble_pendiente else "✔ confirmado / libre"))

    def _leer_d_inicial(self):
        d = self.link.get(PARAM_D)
        try:
            if d not in (None, ""):
                self.var_d.set(float(str(d).strip()))
        except ValueError:
            pass

    # -------------------------------------------------------------------------
    # Modo / receta / d
    # -------------------------------------------------------------------------
    def _cambiar_modo(self):
        if self.var_modo.get() == "C":
            self.cmb_receta.config(values=("C0",))
            self.var_receta.set("C0")
        else:
            self.cmb_receta.config(values=("E1", "E2", "E3"))
            if self.var_receta.get() == "C0":
                self.var_receta.set("E1")
        self._actualizar_receta()

    def _actualizar_receta(self):
        r = self.var_receta.get()
        self.lbl_receta.config(text=f"{DESCRIPCION[r]}  (rutina {RECETAS[r]})")

    def aplicar_d(self):
        try:
            d = float(self.var_d.get())
        except (tk.TclError, ValueError):
            messagebox.showwarning("Valor inválido", "d debe ser un número en mm.")
            return
        if not 0 <= d <= 60:
            messagebox.showwarning("Fuera de rango", "d debe estar entre 0 y 60 mm.")
            return
        if self.link.set(PARAM_D, d):
            self.alarma(f"Profundidad de encaje d = {d:.1f} mm aplicada.", critica=False)
        else:
            self.alarma("Sin conexión con RoboDK: d no aplicada.")

    # -------------------------------------------------------------------------
    # Órdenes
    # -------------------------------------------------------------------------
    def iniciar(self):
        receta = self.var_receta.get()
        rutina = RECETAS[receta]

        if self.stop_activo:
            self.alarma("START bloqueado: STOP enclavado. Libera STOP y haz RESET.")
            return
        if rutina == 0:
            self.alarma("Receta C0: el programa del Motoman no tiene rutina de "
                        "transferencia; START no enviado.", critica=False)
            return

        if self.var_coord.get():
            faltan = []
            if not self.kit_listo:
                faltan.append("KIT_LISTO de la estación 2")
            if not self.var_zona.get():
                faltan.append("zona de inserción habilitada")
            if self.ensamble_pendiente:
                faltan.append("acuse de la estación 4 del ensamble anterior")
            if faltan:
                self.alarma("Bloqueo de transferencia, falta: " + "; ".join(faltan) + ".")
                return

        self.link.set("DI_R1", rutina & 1)
        self.link.set("DI_R2", (rutina >> 1) & 1)
        self.pulso("START")
        self.registrar("ORDEN", "START", f"rutina {rutina}")
        if self.kit_listo:
            self.kit_listo = False
            self.est_vars[2].set("READY")
            self._refrescar_banderas()

    def alternar_stop(self):
        if not self.stop_activo:
            if self.link.set("DI_STOP", 1):
                self.stop_activo = True
                self.btn_stop.config(text="LIBERAR STOP", bg="#fdd835", fg="black",
                                     activebackground="#f9a825")
                self.registrar("ORDEN", "STOP activado")
            else:
                self.alarma("Sin conexión con RoboDK: STOP NO enviado.")
        else:
            if self.link.set("DI_STOP", 0):
                self.stop_activo = False
                self.btn_stop.config(text="■ STOP", bg="#e53935", fg="white",
                                     activebackground="#b71c1c")
                self.alarma("STOP liberado. Pulsa RESET para reanudar.", critica=False)
                self.registrar("ORDEN", "STOP liberado")

    def reset(self):
        if self.stop_activo:
            self.alarma("RESET rechazado: primero libera STOP (condición de seguridad).")
            return
        self.pulso("RESET")
        self.registrar("ORDEN", "RESET")

    def home(self):
        if self.stop_activo:
            self.alarma("HOME rechazado: STOP enclavado.")
            return
        self.pulso("HOME")
        self.registrar("ORDEN", "HOME")

    def terminar_control(self):
        if messagebox.askyesno("Terminar programa",
                               "¿Detener el programa de control proyecto_v2.py?"):
            self.link.set(PARAM_SALIR, 1)
            self.registrar("ORDEN", "Cierre del programa de control")

    # -------------------------------------------------------------------------
    # Estaciones simuladas
    # -------------------------------------------------------------------------
    def sim_clasificar(self):
        self.cont["detectadas"] += 1
        self.cont["clasificadas"] += 1
        self.est_vars[1].set("RUN")
        self.root.after(500, lambda: self.est_vars[1].set("READY"))
        self.registrar("SIM", "Estación 1 clasificó una pieza")
        self._refrescar_contadores()

    def sim_kit_listo(self):
        if self.kit_listo:
            self.alarma("La estación 2 ya había entregado KIT_LISTO.", critica=False)
            return
        self.kit_listo = True
        self.cont["orientadas"] += 1
        self.est_vars[2].set("DONE")
        self.registrar("SIM", "Estación 2 → KIT_LISTO")
        self._refrescar_banderas()
        self._refrescar_contadores()

    def sim_verificar(self, aprobado: bool):
        if not self.ensamble_pendiente:
            self.alarma("Estación 4: no hay ENSAMBLE_LISTO pendiente de verificar.", critica=False)
            return
        self.ensamble_pendiente = False
        self.cont["aceptadas" if aprobado else "rechazadas"] += 1
        self.est_vars[4].set("DONE")
        self.root.after(600, lambda: self.est_vars[4].set("READY"))
        self.registrar("SIM", "Estación 4 " + ("APROBADO" if aprobado else "RECHAZADO"))
        self._refrescar_banderas()
        self._refrescar_contadores()

    def reiniciar_contadores(self):
        if messagebox.askyesno("Contadores", "¿Poner todos los contadores en cero?"):
            for k in self.cont:
                self.cont[k] = 0
            self.tiempos.clear()
            self._refrescar_contadores()
            self.registrar("HMI", "Contadores reiniciados")

    # -------------------------------------------------------------------------
    # Lectura periódica de RoboDK
    # -------------------------------------------------------------------------
    def _refrescar_contadores(self):
        for k, lbl in self.lbl_cont.items():
            lbl.config(text=str(self.cont[k]))
        if self.tiempos:
            ult = self.tiempos[-1]
            prom = sum(self.tiempos) / len(self.tiempos)
            txt = f"Último ciclo: {ult:.1f} s   |   Promedio: {prom:.1f} s   |   Ciclos: {len(self.tiempos)}"
        else:
            txt = "Último ciclo: —   |   Promedio: —   |   Ciclos: 0"
        self.lbl_tiempos.config(text=txt)

    def ciclo_lectura(self):
        try:
            self._leer_y_pintar()
        except Exception as e:  # la HMI nunca debe morir por una lectura
            self.lbl_estado_txt.config(text=f"Error de lectura: {e}")
        finally:
            self.root.after(POLL_MS, self.ciclo_lectura)

    def _leer_y_pintar(self):
        self.lbl_reloj.config(text=datetime.now().strftime("%d/%m/%Y  %H:%M:%S"))

        if not self.link.ok:
            self.link.conectar()
        salidas = {n: a_bit(self.link.get(f"DO_{n}")) for n in SALIDAS}
        estado_txt = self.link.get(PARAM_ESTADO)
        prog = self.link.get(PARAM_PROGRESO)
        log = self.link.get(PARAM_LOG)

        if self.link.ok:
            self.lbl_conexion.config(text=" RoboDK: conectado ", bg="#2e7d32")
        else:
            self.lbl_conexion.config(text=" RoboDK: SIN CONEXIÓN ", bg="#c62828")
            return

        # Estado de la estación 3 (prioridad: FAULT > RUN > WAIT > DONE > READY > IDLE)
        estado = "IDLE"
        for n in ("FAULT", "RUN", "WAIT", "DONE", "READY", "IDLE"):
            if salidas[n]:
                estado = n
                break
        self.lbl_est3.config(text=estado, bg=COLORES[estado])
        for n, lbl in self.leds.items():
            lbl.config(bg=COLORES[n] if salidas[n] else LED_APAGADO,
                       fg="white" if salidas[n] else "#444")
        self.lbl_estado_txt.config(text=estado_txt or "—")
        try:
            p = float(prog) if prog not in (None, "") else 0.0
        except ValueError:
            p = 0.0
        self.barra["value"] = p
        self.lbl_prog.config(text=f"{p:.0f} %")

        if log is not None and log != self.ultimo_log:
            self.ultimo_log = log
            self.txt_log.config(state="normal")
            self.txt_log.delete("1.0", "end")
            self.txt_log.insert("end", log)
            self.txt_log.see("end")
            self.txt_log.config(state="disabled")

        # Detección de transiciones (flancos) para contadores, tiempos y alarmas
        if self.primera_lectura:
            self.primera_lectura = False
        else:
            if salidas["RUN"] and not self.prev["RUN"]:
                self.t_inicio = time.time()
                self.receta_en_curso = self.var_receta.get()
                self.est_vars[2].set("READY")
                self.registrar("ESTADO", "RUN: inicio de ciclo", self.receta_en_curso)

            if salidas["DONE"] and not self.prev["DONE"]:
                dur = time.time() - self.t_inicio if self.t_inicio else None
                self.cont["ensambladas"] += 1
                self.ensamble_pendiente = True
                self.est_vars[4].set("WAIT")
                if dur is not None:
                    self.tiempos.append(dur)
                self.registrar("CICLO", "ENSAMBLE_LISTO",
                               f"{dur:.2f} s" if dur is not None else "")
                self.alarma("ENSAMBLE_LISTO: esperando acuse de la estación 4.", critica=False)
                self._refrescar_banderas()
                self._refrescar_contadores()

            if salidas["FAULT"] and not self.prev["FAULT"]:
                self.alarma("Parada de seguridad / FAULT en estación 3.")
                self.registrar("ESTADO", "FAULT")

            if self.prev["FAULT"] and not salidas["FAULT"]:
                self.alarma("FAULT liberado (RESET aplicado).", critica=False)

        self.prev = salidas

    # -------------------------------------------------------------------------
    def cerrar(self):
        if self.stop_activo and not messagebox.askyesno(
                "STOP enclavado",
                "STOP sigue activo en RoboDK. Si cierras la HMI no podrás liberarlo desde aquí.\n¿Cerrar de todas formas?"):
            return
        self.registrar("HMI", "HMI cerrada")
        self.root.destroy()


def main():
    root = tk.Tk()
    HMI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
