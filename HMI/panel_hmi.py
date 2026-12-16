# -*- coding: utf-8 -*-
"""
panel_hmi.py
Interfaz Humano-Máquina (HMI) en tkinter para operar programa_principal.py
conectado a una estación abierta de RoboDK.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from robodk.robolink import Robolink


NOMBRES_RUTINAS = {
    0: "0 - Ninguna",
    1: "1 - T y dos tubos",
    2: "2 - Unión",
    3: "3 - Codo con ajuste a la izquierda",
}

SALIDAS_INFO = [
    ("IDLE",  "Inicializada, sin orden activa",         "#4caf50"),
    ("READY", "Preparada para recibir START",           "#2196f3"),
    ("RUN",   "Ejecutando receta / movimiento",         "#00bcd4"),
    ("WAIT",  "Esperando acuse / agarre / liberación",  "#ff9800"),
    ("FAULT", "Falla o paro de emergencia",             "#f44336"),
    ("DONE",  "Operación terminada",                    "#8bc34a"),
]

PULSO_MS = 400
REFRESCO_MS = 150


def a_bit(valor) -> int:
    if valor is None:
        return 0
    s = str(valor).strip()
    if not s:
        return 0
    try:
        return 1 if float(s) != 0.0 else 0
    except ValueError:
        return 0


class PanelHMI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("HMI - Celda Pick & Place (Motoman MH6)")
        self.root.geometry("760x660")
        self.root.configure(bg="#1e1e1e")

        # Conexión a la estación de RoboDK abierta
        try:
            self.rdk = Robolink()
        except Exception as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a RoboDK:\n{e}")
            raise

        self.var_r1 = tk.IntVar(value=a_bit(self.rdk.getParam("DI_R1")))
        self.var_r2 = tk.IntVar(value=a_bit(self.rdk.getParam("DI_R2")))
        self.stop_activo = bool(a_bit(self.rdk.getParam("DI_STOP")))
        self.ultimo_log = ""
        self.leds = {}

        self._construir_interfaz()
        self._actualizar_rutina_label()
        self._actualizar_aspecto_stop()
        self._refrescar()

    # -------------------------------------------------------------------------
    # Construcción de widgets
    # -------------------------------------------------------------------------
    def _construir_interfaz(self):
        # 1) Indicador de estado en texto grande
        frame_estado = tk.Frame(self.root, bg="#2b2b2b", padx=12, pady=10)
        frame_estado.pack(fill="x", padx=10, pady=(10, 6))

        self.lbl_estado = tk.Label(
            frame_estado,
            text="Conectando...",
            font=("Segoe UI", 18, "bold"),
            fg="#ffffff",
            bg="#2b2b2b",
        )
        self.lbl_estado.pack()

        # Barra de progreso de la rutina
        self.barra_progreso = ttk.Progressbar(
            frame_estado, orient="horizontal", mode="determinate", maximum=100
        )
        self.barra_progreso.pack(fill="x", pady=(8, 0))

        # 2) Panel central: Controles (izq) + LEDs (der)
        frame_centro = tk.Frame(self.root, bg="#1e1e1e")
        frame_centro.pack(fill="x", padx=10, pady=6)

        # --- Columna izquierda: Rutinas y botones de mando ---
        frame_izq = tk.LabelFrame(
            frame_centro, text=" Mando y Selección ", fg="#e0e0e0", bg="#262626",
            font=("Segoe UI", 10, "bold"), padx=10, pady=10
        )
        frame_izq.pack(side="left", fill="both", expand=True, padx=(0, 6))

        # Interruptores R1 y R2
        f_rut = tk.Frame(frame_izq, bg="#262626")
        f_rut.pack(fill="x", pady=(0, 6))

        tk.Checkbutton(
            f_rut, text="R1 (bit 0)", variable=self.var_r1, command=self._on_rutina_cambio,
            font=("Segoe UI", 11, "bold"), fg="#ffffff", bg="#262626",
            selectcolor="#3c3c3c", activebackground="#262626", activeforeground="#ffffff"
        ).pack(side="left", padx=(0, 15))

        tk.Checkbutton(
            f_rut, text="R2 (bit 1)", variable=self.var_r2, command=self._on_rutina_cambio,
            font=("Segoe UI", 11, "bold"), fg="#ffffff", bg="#262626",
            selectcolor="#3c3c3c", activebackground="#262626", activeforeground="#ffffff"
        ).pack(side="left")

        self.lbl_rutina = tk.Label(
            frame_izq, text="Rutina: 0 - Ninguna",
            font=("Segoe UI", 11, "bold"), fg="#90caf9", bg="#262626", anchor="w"
        )
        self.lbl_rutina.pack(fill="x", pady=(0, 10))

        # Botón STOP (interruptor enclavado)
        self.btn_stop = tk.Button(
            frame_izq, text="STOP (PARO)", command=self._toggle_stop,
            font=("Segoe UI", 13, "bold"), height=2, cursor="hand2"
        )
        self.btn_stop.pack(fill="x", pady=(0, 10))

        # Pulsadores START, HOME, RESET (pulso de 400 ms)
        f_btns = tk.Frame(frame_izq, bg="#262626")
        f_btns.pack(fill="x", pady=(0, 10))

        self.btn_start = tk.Button(
            f_btns, text="START", bg="#2e7d32", fg="white",
            font=("Segoe UI", 11, "bold"), height=2, width=10, cursor="hand2",
            command=lambda: self._pulsar_di("START", self.btn_start)
        )
        self.btn_start.pack(side="left", expand=True, fill="x", padx=(0, 4))

        self.btn_home = tk.Button(
            f_btns, text="HOME", bg="#1565c0", fg="white",
            font=("Segoe UI", 11, "bold"), height=2, width=10, cursor="hand2",
            command=lambda: self._pulsar_di("HOME", self.btn_home)
        )
        self.btn_home.pack(side="left", expand=True, fill="x", padx=4)

        self.btn_reset = tk.Button(
            f_btns, text="RESET", bg="#ef6c00", fg="white",
            font=("Segoe UI", 11, "bold"), height=2, width=10, cursor="hand2",
            command=lambda: self._pulsar_di("RESET", self.btn_reset)
        )
        self.btn_reset.pack(side="left", expand=True, fill="x", padx=(4, 0))

        # Ajuste en vivo de la constante "d"
        f_d = tk.Frame(frame_izq, bg="#262626")
        f_d.pack(fill="x", pady=(4, 0))

        tk.Label(
            f_d, text="Encaje d (mm):", fg="#e0e0e0", bg="#262626", font=("Segoe UI", 10)
        ).pack(side="left")

        d_actual = self.rdk.getParam("HMI_D")
        self.entry_d = tk.Entry(f_d, width=8, font=("Segoe UI", 10))
        self.entry_d.insert(0, str(d_actual) if d_actual not in (None, "") else "18.0")
        self.entry_d.pack(side="left", padx=6)

        tk.Button(
            f_d, text="Aplicar d", command=self._aplicar_d,
            bg="#424242", fg="white", font=("Segoe UI", 9, "bold"), cursor="hand2"
        ).pack(side="left")

        # --- Columna derecha: LEDs de salidas digitales ---
        frame_der = tk.LabelFrame(
            frame_centro, text=" Salidas Digitales (DO) ", fg="#e0e0e0", bg="#262626",
            font=("Segoe UI", 10, "bold"), padx=10, pady=10
        )
        frame_der.pack(side="right", fill="both", expand=True, padx=(6, 0))

        for nombre, descripcion, color_on in SALIDAS_INFO:
            fila = tk.Frame(frame_der, bg="#262626")
            fila.pack(fill="x", pady=4)

            canvas = tk.Canvas(fila, width=22, height=22, bg="#262626", highlightthickness=0)
            oval = canvas.create_oval(3, 3, 19, 19, fill="#424242", outline="#757575", width=1.5)
            canvas.pack(side="left", padx=(0, 8))

            tk.Label(
                fila, text=f"{nombre:<6}", fg="#ffffff", bg="#262626",
                font=("Consolas", 11, "bold")
            ).pack(side="left")

            tk.Label(
                fila, text=descripcion, fg="#bdbdbd", bg="#262626",
                font=("Segoe UI", 9)
            ).pack(side="left", padx=(4, 0))

            self.leds[nombre] = (canvas, oval, color_on)

        # 3) Registro de eventos
        frame_log = tk.LabelFrame(
            self.root, text=" Registro de Eventos ", fg="#e0e0e0", bg="#262626",
            font=("Segoe UI", 10, "bold"), padx=8, pady=8
        )
        frame_log.pack(fill="both", expand=True, padx=10, pady=6)

        self.txt_log = scrolledtext.ScrolledText(
            frame_log, height=10, state="disabled",
            bg="#121212", fg="#dcdcdc", font=("Consolas", 9)
        )
        self.txt_log.pack(fill="both", expand=True)

        # 4) Botón inferior para terminar el programa principal
        frame_pie = tk.Frame(self.root, bg="#1e1e1e")
        frame_pie.pack(fill="x", padx=10, pady=(4, 10))

        tk.Button(
            frame_pie, text="Terminar programa principal",
            command=self._terminar_programa,
            bg="#616161", fg="white", font=("Segoe UI", 10, "bold"), cursor="hand2"
        ).pack(side="right")

    # -------------------------------------------------------------------------
    # Acciones del operador
    # -------------------------------------------------------------------------
    def _set_di(self, nombre: str, valor: int):
        try:
            self.rdk.setParam(f"DI_{nombre}", int(valor))
        except Exception:
            pass

    def _on_rutina_cambio(self):
        self._set_di("R1", self.var_r1.get())
        self._set_di("R2", self.var_r2.get())
        self._actualizar_rutina_label()

    def _actualizar_rutina_label(self):
        rutina = self.var_r1.get() | (self.var_r2.get() << 1)
        self.lbl_rutina.config(text=f"Rutina seleccionada: {NOMBRES_RUTINAS[rutina]}")

    def _toggle_stop(self):
        self.stop_activo = not self.stop_activo
        self._set_di("STOP", 1 if self.stop_activo else 0)
        self._actualizar_aspecto_stop()

    def _actualizar_aspecto_stop(self):
        if self.stop_activo:
            self.btn_stop.config(
                text="STOP ACTIVO (clic para liberar)",
                bg="#d32f2f", fg="white", relief="sunken"
            )
        else:
            self.btn_stop.config(
                text="STOP (PARO DE EMERGENCIA)",
                bg="#4a1c1c", fg="#ffcdd2", relief="raised"
            )

    def _pulsar_di(self, nombre: str, boton: tk.Button):
        """Envía un pulso de 1 durante PULSO_MS (400 ms) sin bloquear tkinter."""
        self._set_di(nombre, 1)
        boton.config(relief="sunken")

        def soltar_pulso():
            self._set_di(nombre, 0)
            boton.config(relief="raised")

        self.root.after(PULSO_MS, soltar_pulso)

    def _aplicar_d(self):
        try:
            valor = float(self.entry_d.get().strip())
            self.rdk.setParam("HMI_D", valor)
        except ValueError:
            messagebox.showwarning("Valor inválido", "Ingresa un número válido para 'd' (en mm).")

    def _terminar_programa(self):
        if messagebox.askyesno("Confirmar", "¿Detener el programa principal en RoboDK?"):
            self.rdk.setParam("HMI_SALIR", 1)

    # -------------------------------------------------------------------------
    # Refresco periódico desde RoboDK
    # -------------------------------------------------------------------------
    def _refrescar(self):
        try:
            # Estado en texto grande
            estado = str(self.rdk.getParam("HMI_ESTADO") or "Sin conexión con programa")
            self.lbl_estado.config(text=estado)
            if "Paro" in estado:
                self.lbl_estado.config(fg="#ff5252")
            elif "Ejecutando" in estado:
                self.lbl_estado.config(fg="#4fc3f7")
            elif "Terminado" in estado:
                self.lbl_estado.config(fg="#aed581")
            else:
                self.lbl_estado.config(fg="#ffffff")

            # LEDs de salidas
            for nombre, (canvas, oval, color_on) in self.leds.items():
                encendido = a_bit(self.rdk.getParam(f"DO_{nombre}")) == 1
                canvas.itemconfig(oval, fill=color_on if encendido else "#3a3a3a")

            # Barra de progreso
            prog_raw = self.rdk.getParam("HMI_PROGRESO")
            try:
                self.barra_progreso["value"] = float(prog_raw) if prog_raw not in (None, "") else 0
            except ValueError:
                pass

            # Registro de eventos (solo repinta si cambió)
            log_actual = str(self.rdk.getParam("HMI_LOG") or "")
            if log_actual != self.ultimo_log:
                self.ultimo_log = log_actual
                self.txt_log.config(state="normal")
                self.txt_log.delete("1.0", "end")
                self.txt_log.insert("end", log_actual)
                self.txt_log.see("end")
                self.txt_log.config(state="disabled")

        except Exception:
            self.lbl_estado.config(text="Error leyendo RoboDK", fg="#ffab40")

        self.root.after(REFRESCO_MS, self._refrescar)


if __name__ == "__main__":
    ventana = tk.Tk()
    app = PanelHMI(ventana)
    ventana.mainloop()
