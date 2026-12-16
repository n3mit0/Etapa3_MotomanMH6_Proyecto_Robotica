from robodk.robolink import Robolink
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

# =============================================================================
# PALETA DE COLORES (MODIFICA AQUÍ)
# =============================================================================
COLORES = {
    # Fondos
    "fondo_ventana":     "#f4f1f8",  # Gris lavanda muy suave de fondo general
    "fondo_estado":      "#e6c2f9",  # Lila pastel del panel superior ("pulso")
    "fondo_paneles":     "#ffffff",  # Blanco puro para las tarjetas
    "fondo_checkbox":    "#ffffff",  # Blanco integrado con el panel
    "fondo_log":         "#f7f6fb",  # Gris lavanda muy claro del Registro de Eventos

    # Textos
    "texto_principal":   "#1c1926",  # Gris carbón muy oscuro
    "texto_titulos":     "#1c1926",  # Mismo tono oscuro para títulos de paneles
    "texto_secundario":  "#3d394a",  # Gris oscuro suave para descripciones
    "texto_rutina":      "#1c1926",
    "texto_log":         "#1c1926",  # Texto oscuro sobre fondo claro del log

    # Estados en texto grande
    "estado_normal":     "#1c1926",
    "estado_paro":       "#E22525",
    "estado_ejecutando": "#2456E5",
    "estado_terminado":  "#10B97E",

    # Botones
    "btn_stop_inactivo_bg": "#b91c1c",  # Rojo más oscuro para estado inactivo
    "btn_stop_inactivo_fg": "#fee2e2",
    "btn_stop_activo_bg":   "#E22525",  # Rojo del botón STOP (paro de emergencia)
    "btn_stop_activo_fg":   "#ffffff",
    "btn_stop_borde_claro": "#ED4444",  # Franjas claras del borde de STOP
    "btn_start_bg":         "#10B97E",  # Verde esmeralda del botón START
    "btn_home_bg":          "#2456E5",  # Azul rey del botón HOME
    "btn_reset_bg":         "#FAA107",  # Naranja ámbar del botón RESET
    "btn_aplicar_d_bg":     "#9b26d9",  # Morado vibrante del botón "Aplicar d"
    "btn_terminar_bg":      "#2b2e3b",  # Gris pizarra oscuro de "Terminar programa"
    "btn_texto":            "#ffffff",

    # LEDs (apagado)
    "led_apagado":          "#95A4B6",  # Centro gris apagado
    "led_borde":            "#DFE3E8",  # Aro gris apagado
    "led_apagado_etiqueta": "#D3DBE4",  # Fondo de etiqueta apagado

    # LEDs (encendidos - centro)
    "led_IDLE":             "#20E395",  # Verde
    "led_READY":            "#2D80FB",  # Azul
    "led_RUN":              "#06B6D4",  # Cian (en movimiento)
    "led_WAIT":             "#F59E0B",  # Ámbar (en espera)
    "led_FAULT":            "#EF4444",  # Rojo (falla o emergencia)
    "led_DONE":             "#9333EA",  # Morado (terminado)

    # LEDs (encendidos - halo)
    "led_IDLE_halo":        "#95ECCA",
    "led_READY_halo":       "#A2C4FD",
    "led_RUN_halo":         "#9BE2EE",
    "led_WAIT_halo":        "#FBD89D",
    "led_FAULT_halo":       "#F9B4B4",
    "led_DONE_halo":        "#D4ADF7",

    # LEDs (encendidos - fondo de etiqueta)
    "led_IDLE_etiqueta":    "#B3EED8",
    "led_READY_etiqueta":   "#BCD2FD",
    "led_RUN_etiqueta":     "#C6EFF6",  # Tono suave a juego con RUN
    "led_WAIT_etiqueta":    "#FDE8C4",  # Tono suave a juego con WAIT
    "led_FAULT_etiqueta":   "#FCD2D2",  # Tono suave a juego con FAULT
    "led_DONE_etiqueta":    "#E5CEFA",  # Tono suave a juego con DONE

    # Botones de rutina (con íconos)
    "btn_rutina_bg":        "#f4f1f8",  # Fondo normal
    "btn_rutina_sel_bg":    "#e6c2f9",  # Fondo cuando está seleccionada
    "btn_rutina_sel_borde": "#9b26d9",  # Borde morado al estar activa
}

NOMBRES_RUTINAS = {
    0: "0 - Ninguna",
    1: "1 - T y dos tubos",
    2: "2 - Unión",
    3: "3 - Codo con ajuste a la izquierda",
}

SALIDAS_INFO = [
    ("IDLE",  "Inicializada, sin orden activa",         COLORES["led_IDLE"]),
    ("READY", "Preparada para recibir START",           COLORES["led_READY"]),
    ("RUN",   "Ejecutando receta / movimiento",         COLORES["led_RUN"]),
    ("WAIT",  "Esperando acuse / agarre / liberación",  COLORES["led_WAIT"]),
    ("FAULT", "Falla o paro de emergencia",             COLORES["led_FAULT"]),
    ("DONE",  "Operación terminada",                    COLORES["led_DONE"]),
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

class BarraProgresoRedondeada(tk.Canvas):
    def __init__(
        self,
        parent,
        altura=14,
        maximum=100,
        value=0,
        color_fondo="#ffffff",
        color_relleno="#9b26d9",
        bg=None,
        **kwargs,
    ):
        bg_canvas = bg or parent.cget("bg")
        super().__init__(
            parent, height=altura, bg=bg_canvas, highlightthickness=0, **kwargs
        )
        self._altura = altura
        self._maximo = maximum
        self._valor = value
        self._color_fondo = color_fondo
        self._color_relleno = color_relleno

        self.bind("<Configure>", lambda e: self._dibujar())

    def set(self, valor: float):
        self._valor = max(0.0, min(float(valor), self._maximo))
        self._dibujar()

    def get(self) -> float:
        return self._valor

    # Permite seguir usando barra["value"] = 50 igual que en ttk.Progressbar
    def __setitem__(self, key, value):
        if key == "value":
            self.set(value)
        elif key == "maximum":
            self._maximo = float(value)
            self._dibujar()
        else:
            super().__setitem__(key, value)

    def _dibujar(self):
        self.delete("all")
        ancho = self.winfo_width()
        alto = self._altura
        if ancho <= alto:
            return

        grosor = alto - 2
        radio = grosor / 2
        y = alto / 2
        x_ini = radio + 1
        x_fin = ancho - radio - 1

        # Fondo de la barra
        self.create_line(
            x_ini, y, x_fin, y,
            width=grosor,
            fill=self._color_fondo,
            capstyle=tk.ROUND,
        )

        # Relleno de progreso
        if self._valor > 0 and self._maximo > 0:
            proporcion = self._valor / self._maximo
            x_prog = x_ini + (x_fin - x_ini) * proporcion
            self.create_line(
                x_ini, y, x_prog, y,
                width=grosor,
                fill=self._color_relleno,
                capstyle=tk.ROUND,
            )

class BotonRedondeado(tk.Canvas):
    def __init__(
        self,
        parent,
        text="",
        bg="#2456E5",
        fg="#ffffff",
        font=("Segoe UI", 11, "bold"),
        command=None,
        radio=10,
        altura=42,
        ancho=100,
        bg_padre=None,
        **kwargs,
    ):
        self._bg_padre = bg_padre or parent.cget("bg")
        super().__init__(
            parent,
            width=ancho,
            height=altura,
            bg=self._bg_padre,
            highlightthickness=0,
            cursor="hand2",
            **kwargs,
        )
        self._text = text
        self._bg_color = bg
        self._fg_color = fg
        self._font = font
        self._command = command
        self._radio = radio
        self._presionado = False

        self.bind("<Configure>", lambda e: self._dibujar())
        self.bind("<ButtonPress-1>", self._al_presionar)
        self.bind("<ButtonRelease-1>", self._al_soltar)

    def _al_presionar(self, _event):
        self._presionado = True
        self._dibujar()

    def _al_soltar(self, event):
        self._presionado = False
        self._dibujar()
        if (
            self._command
            and 0 <= event.x <= self.winfo_width()
            and 0 <= event.y <= self.winfo_height()
        ):
            self._command()
            
    def _oscurecer(self, hex_color: str, factor: float = 0.82) -> str:
        hex_color = hex_color.lstrip("#")
        r = int(int(hex_color[0:2], 16) * factor)
        g = int(int(hex_color[2:4], 16) * factor)
        b = int(int(hex_color[4:6], 16) * factor)
        return f"#{r:02x}{g:02x}{b:02x}"

    def _dibujar(self):
        self.delete("all")
        w = self.winfo_width()
        h = self.winfo_height()
        if w <= 2 or h <= 2:
            return

        r = min(self._radio, w // 2, h // 2)
        desplazamiento = 1 if self._presionado else 0
        color = self._oscurecer(self._bg_color) if self._presionado else self._bg_color

        # Rectángulo redondeado (4 círculos en esquinas + 2 rectángulos centrales)
        self.create_oval(0, 0, 2 * r, 2 * r, fill=color, outline="")
        self.create_oval(w - 2 * r, 0, w, 2 * r, fill=color, outline="")
        self.create_oval(0, h - 2 * r, 2 * r, h, fill=color, outline="")
        self.create_oval(w - 2 * r, h - 2 * r, w, h, fill=color, outline="")
        self.create_rectangle(r, 0, w - r, h, fill=color, outline="")
        self.create_rectangle(0, r, w, h - r, fill=color, outline="")

        # Texto centrado
        self.create_text(
            w / 2,
            h / 2 + desplazamiento,
            text=self._text,
            fill=self._fg_color,
            font=self._font,
        )

    # Compatible con las llamadas .config(...) que ya tienes en PanelHMI
    def config(self, **kwargs):
        if "text" in kwargs:
            self._text = kwargs.pop("text")
        if "bg" in kwargs:
            self._bg_color = kwargs.pop("bg")
        if "fg" in kwargs:
            self._fg_color = kwargs.pop("fg")
        if "relief" in kwargs:
            self._presionado = kwargs.pop("relief") == "sunken"
        if kwargs:
            super().config(**kwargs)
        self._dibujar()

    configure = config

class PanelHMI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("HMI - Celda Pick & Place (Motoman MH6)")
        self.root.geometry("760x660")
        self.root.configure(bg=COLORES["fondo_ventana"])

        try:
            self.rdk = Robolink()
        except Exception as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a RoboDK:\n{e}")
            raise

        r1_ini = a_bit(self.rdk.getParam("DI_R1"))
        r2_ini = a_bit(self.rdk.getParam("DI_R2"))
        self.rutina_actual = r1_ini | (r2_ini << 1)
        self.stop_activo = bool(a_bit(self.rdk.getParam("DI_STOP")))
        self.ultimo_log = ""
        self.leds = {}
        self.btns_rutina = {}

        # Cargar íconos (si salen muy grandes, agrega .subsample(2, 2) al final)
        self.iconos_rutina = {
            1: tk.PhotoImage(file=r"C:\Users\Nemito\Documents\Uni\robotica\proyecto\Images\te_icon.png").subsample(20, 20),
            2: tk.PhotoImage(file=r"C:\Users\Nemito\Documents\Uni\robotica\proyecto\Images\union_icon.png").subsample(10, 10),
            3: tk.PhotoImage(file=r"C:\Users\Nemito\Documents\Uni\robotica\proyecto\Images\codo_icon.png").subsample(10, 10),
        }
        
        self.stop_activo = bool(a_bit(self.rdk.getParam("DI_STOP")))
        self.ultimo_log = ""
        self.leds = {}

        self._construir_interfaz()

        # Cargar el valor actual de "d" desde RoboDK si existe
        d_actual = self.rdk.getParam("HMI_D")
        if d_actual not in (None, ""):
            self.entry_d.delete(0, "end")
            self.entry_d.insert(0, str(d_actual))

        self._actualizar_botones_rutina()
        self._actualizar_aspecto_stop()
        self._refrescar()

    # -------------------------------------------------------------------------
    # Construcción de widgets
    # -------------------------------------------------------------------------
    def _construir_interfaz(self):
        # 1) Indicador de estado en texto grande
        frame_estado = tk.Frame(
            self.root, bg=COLORES["fondo_estado"], padx=12, pady=10
        )
        frame_estado.pack(fill="x", padx=10, pady=(10, 6))

        self.lbl_estado = tk.Label(
            frame_estado,
            text="Listo",
            font=("Segoe UI", 18, "bold"),
            fg=COLORES["estado_normal"],
            bg=COLORES["fondo_estado"],
        )
        self.lbl_estado.pack()

        # Barra de progreso de la rutina
        self.barra_progreso = BarraProgresoRedondeada(
            frame_estado,
            altura=14,
            maximum=100,
            value=35,
            color_fondo=COLORES["fondo_paneles"],   # Blanco suave sobre el lila
            color_relleno=COLORES["btn_start_bg"],  # O usa btn_aplicar_d_bg si la prefieres morada
            bg=COLORES["fondo_estado"],
        )
        self.barra_progreso.pack(fill="x", pady=(8, 0))

        # 2) Panel central: Controles (izq) + LEDs (der)
        frame_centro = tk.Frame(self.root, bg=COLORES["fondo_ventana"])
        frame_centro.pack(fill="x", padx=10, pady=6)

        # --- Columna izquierda: Rutinas y botones de mando ---
        frame_izq = tk.LabelFrame(
            frame_centro,
            text=" Mando y Selección ",
            fg=COLORES["texto_titulos"],
            bg=COLORES["fondo_paneles"],
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=10,
        )
        frame_izq.pack(side="left", fill="both", expand=True, padx=(0, 6))

        # Interruptores R1 y R2
        f_rut = tk.Frame(frame_izq, bg=COLORES["fondo_paneles"])
        f_rut.pack(fill="x", pady=(0, 6))

        # Botones de selección de rutina con íconos (reemplazan R1 y R2)
        f_rut = tk.Frame(frame_izq, bg=COLORES["fondo_paneles"])
        f_rut.pack(fill="x", pady=(0, 8))

        opciones_rutina = [
            (1, "T y tubos"),
            (2, "Unión"),
            (3, "Codo"),
        ]

        for num, texto in opciones_rutina:
            btn = tk.Button(
                f_rut,
                text=texto,
                image=self.iconos_rutina[num],
                compound="top",  # Imagen arriba, texto abajo
                command=lambda n=num: self._seleccionar_rutina(n),
                font=("Segoe UI", 9, "bold"),
                fg=COLORES["texto_principal"],
                bg=COLORES["btn_rutina_bg"],
                activebackground=COLORES["btn_rutina_sel_bg"],
                relief="flat",
                bd=2,
                highlightthickness=2,
                padx=6,
                pady=6,
                cursor="hand2",
            )
            btn.pack(side="left", expand=True, fill="x", padx=3)
            self.btns_rutina[num] = btn

        self.lbl_rutina = tk.Label(
            frame_izq,
            text="Rutina seleccionada: 0 - Ninguna",
            font=("Segoe UI", 11, "bold"),
            fg=COLORES["texto_rutina"],
            bg=COLORES["fondo_paneles"],
            anchor="w",
        )
        self.lbl_rutina.pack(fill="x", pady=(0, 10))

        # Botón STOP (interruptor enclavado)
        self.btn_stop = BotonRedondeado(
            frame_izq,
            text="STOP (PARO DE EMERGENCIA)",
            command=self._toggle_stop,
            bg=COLORES["btn_stop_inactivo_bg"],
            fg=COLORES["btn_stop_inactivo_fg"],
            font=("Segoe UI", 13, "bold"),
            altura=50,
            radio=12,
        )
        self.btn_stop.pack(fill="x", pady=(0, 10))

        # Pulsadores START, HOME, RESET
        f_btns = tk.Frame(frame_izq, bg=COLORES["fondo_paneles"])
        f_btns.pack(fill="x", pady=(0, 10))

        self.btn_start = BotonRedondeado(
            f_btns,
            text="START",
            bg=COLORES["btn_start_bg"],
            fg=COLORES["btn_texto"],
            font=("Segoe UI", 11, "bold"),
            altura=44,
            radio=10,
            command=lambda: self._pulsar_boton("START", self.btn_start),
        )
        self.btn_start.pack(side="left", expand=True, fill="x", padx=(0, 4))

        self.btn_home = BotonRedondeado(
            f_btns,
            text="HOME",
            bg=COLORES["btn_home_bg"],
            fg=COLORES["btn_texto"],
            font=("Segoe UI", 11, "bold"),
            altura=44,
            radio=10,
            command=lambda: self._pulsar_boton("HOME", self.btn_home),
        )
        self.btn_home.pack(side="left", expand=True, fill="x", padx=4)

        self.btn_reset = BotonRedondeado(
            f_btns,
            text="RESET",
            bg=COLORES["btn_reset_bg"],
            fg=COLORES["btn_texto"],
            font=("Segoe UI", 11, "bold"),
            altura=44,
            radio=10,
            command=lambda: self._pulsar_boton("RESET", self.btn_reset),
        )
        self.btn_reset.pack(side="left", expand=True, fill="x", padx=(4, 0))
        
        # Ajuste en vivo de la constante "d"
        f_d = tk.Frame(frame_izq, bg=COLORES["fondo_paneles"])
        f_d.pack(fill="x", pady=(4, 0))

        tk.Label(
            f_d,
            text="Encaje d (mm):",
            fg=COLORES["texto_titulos"],
            bg=COLORES["fondo_paneles"],
            font=("Segoe UI", 10),
        ).pack(side="left")

        self.entry_d = tk.Entry(f_d, width=8, font=("Segoe UI", 10))
        self.entry_d.insert(0, "18.0")
        self.entry_d.pack(side="left", padx=6)

        BotonRedondeado(
            f_d,
            text="Aplicar d",
            command=self._aplicar_d,
            bg=COLORES["btn_aplicar_d_bg"],
            fg=COLORES["btn_texto"],
            font=("Segoe UI", 9, "bold"),
            altura=30,
            ancho=85,
            radio=8,
        ).pack(side="left")

# --- Columna derecha: LEDs de salidas digitales ---
        frame_der = tk.LabelFrame(
            frame_centro,
            text=" Salidas Digitales (DO) ",
            fg=COLORES["texto_titulos"],
            bg=COLORES["fondo_paneles"],
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=10,
        )
        frame_der.pack(side="right", fill="both", expand=True, padx=(6, 0))

        for nombre, descripcion, color_on in SALIDAS_INFO:
            fila = tk.Frame(frame_der, bg=COLORES["fondo_paneles"])
            fila.pack(fill="x", pady=4)

            canvas = tk.Canvas(
                fila, width=24, height=24, bg=COLORES["fondo_paneles"], highlightthickness=0
            )
            halo = canvas.create_oval(
                2, 2, 22, 22,
                fill=COLORES["led_borde"],
                outline="",
            )
            centro = canvas.create_oval(
                6, 6, 18, 18,
                fill=COLORES["led_apagado"],
                outline="",
            )
            canvas.pack(side="left", padx=(0, 8))

            lbl_nombre = tk.Label(
                fila,
                text=f"{nombre:^6}",
                fg=COLORES["texto_principal"],
                bg=COLORES["led_apagado_etiqueta"],
                font=("Consolas", 10, "bold"),
                padx=4,
                pady=1,
            )
            lbl_nombre.pack(side="left")

            tk.Label(
                fila,
                text=descripcion,
                fg=COLORES["texto_secundario"],
                bg=COLORES["fondo_paneles"],
                font=("Segoe UI", 9),
            ).pack(side="left", padx=(8, 0))

            color_halo = COLORES.get(f"led_{nombre}_halo", COLORES["led_borde"])
            color_etiqueta = COLORES.get(
                f"led_{nombre}_etiqueta", COLORES["led_apagado_etiqueta"]
            )
            self.leds[nombre] = (
                canvas, halo, centro, lbl_nombre, color_on, color_halo, color_etiqueta
            )
        # 3) Registro de eventos
        frame_log = tk.LabelFrame(
            self.root,
            text=" Registro de Eventos ",
            fg=COLORES["texto_titulos"],
            bg=COLORES["fondo_paneles"],
            font=("Segoe UI", 10, "bold"),
            padx=8,
            pady=8,
        )
        frame_log.pack(fill="both", expand=True, padx=10, pady=6)

        self.txt_log = scrolledtext.ScrolledText(
            frame_log,
            height=10,
            state="disabled",
            bg=COLORES["fondo_log"],
            fg=COLORES["texto_log"],
            font=("Consolas", 9),
        )
        self.txt_log.pack(fill="both", expand=True)

        # 4) Botón inferior para terminar el programa principal
        frame_pie = tk.Frame(self.root, bg=COLORES["fondo_ventana"])
        frame_pie.pack(fill="x", padx=10, pady=(4, 10))

        BotonRedondeado(
            frame_pie,
            text="Terminar programa principal",
            command=self._terminar_programa,
            bg=COLORES["btn_terminar_bg"],
            fg=COLORES["btn_texto"],
            font=("Segoe UI", 10, "bold"),
            altura=36,
            ancho=220,
            radio=10,
        ).pack(side="right")

    # -------------------------------------------------------------------------
    # Acciones locales de vista previa (sin RoboDK)
    # -------------------------------------------------------------------------
    def _seleccionar_rutina(self, rutina: int):
        # Si vuelves a pulsar la rutina activa, vuelve a 0 (Ninguna)
        self.rutina_actual = 0 if self.rutina_actual == rutina else rutina

        # Descompone la rutina en bits R1 (bit 0) y R2 (bit 1) para RoboDK
        r1 = self.rutina_actual & 1
        r2 = (self.rutina_actual >> 1) & 1
        self._set_di("R1", r1)
        self._set_di("R2", r2)
        self._actualizar_botones_rutina()

    def _actualizar_botones_rutina(self):
        self.lbl_rutina.config(
            text=f"Rutina seleccionada: {NOMBRES_RUTINAS[self.rutina_actual]}"
        )
        for num, btn in self.btns_rutina.items():
            if num == self.rutina_actual:
                btn.config(
                    bg=COLORES["btn_rutina_sel_bg"],
                    highlightbackground=COLORES["btn_rutina_sel_borde"],
                    relief="solid",
                )
            else:
                btn.config(
                    bg=COLORES["btn_rutina_bg"],
                    highlightbackground=COLORES["fondo_paneles"],
                    relief="flat",
                )

    def _set_di(self, nombre: str, valor: int):
        try:
            self.rdk.setParam(f"DI_{nombre}", int(valor))
        except Exception:
            pass

    def _toggle_stop(self):
        self.stop_activo = not self.stop_activo
        self._set_di("STOP", 1 if self.stop_activo else 0)
        self._actualizar_aspecto_stop()

    def _actualizar_aspecto_stop(self):
        if self.stop_activo:
            self.btn_stop.config(
                text="STOP ACTIVO (clic para liberar)",
                bg=COLORES["btn_stop_activo_bg"],
                fg=COLORES["btn_stop_activo_fg"],
                relief="sunken",
            )
        else:
            self.btn_stop.config(
                text="STOP (PARO DE EMERGENCIA)",
                bg=COLORES["btn_stop_inactivo_bg"],
                fg=COLORES["btn_stop_inactivo_fg"],
                relief="raised",
            )

    def _pulsar_boton(self, nombre: str, boton: tk.Button):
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

    def _set_led(self, nombre: str, encendido: bool):
        canvas, halo, centro, lbl_nombre, color_on, color_halo, color_etiqueta = (
            self.leds[nombre]
        )
        canvas.itemconfig(
            centro, fill=color_on if encendido else COLORES["led_apagado"]
        )
        canvas.itemconfig(
            halo, fill=color_halo if encendido else COLORES["led_borde"]
        )
        lbl_nombre.config(
            bg=color_etiqueta if encendido else COLORES["led_apagado_etiqueta"]
        )

    def _refrescar(self):
        try:
            estado = str(self.rdk.getParam("HMI_ESTADO") or "Sin conexión con programa")
            self.lbl_estado.config(text=estado)
            if "Paro" in estado:
                self.lbl_estado.config(fg=COLORES["estado_paro"])
            elif "Ejecutando" in estado:
                self.lbl_estado.config(fg=COLORES["estado_ejecutando"])
            elif "Terminado" in estado:
                self.lbl_estado.config(fg=COLORES["estado_terminado"])
            else:
                self.lbl_estado.config(fg=COLORES["estado_normal"])

            # Usa tu _set_led personalizado para cada salida
            for nombre in self.leds:
                encendido = a_bit(self.rdk.getParam(f"DO_{nombre}")) == 1
                self._set_led(nombre, encendido)

            prog_raw = self.rdk.getParam("HMI_PROGRESO")
            try:
                self.barra_progreso["value"] = float(prog_raw) if prog_raw not in (None, "") else 0
            except ValueError:
                pass

            log_actual = str(self.rdk.getParam("HMI_LOG") or "")
            if log_actual != self.ultimo_log:
                self.ultimo_log = log_actual
                self.txt_log.config(state="normal")
                self.txt_log.delete("1.0", "end")
                self.txt_log.insert("end", log_actual)
                self.txt_log.see("end")
                self.txt_log.config(state="disabled")

        except Exception:
            self.lbl_estado.config(text="Error leyendo RoboDK", fg=COLORES["estado_paro"])

        self.root.after(REFRESCO_MS, self._refrescar)


if __name__ == "__main__":
    ventana = tk.Tk()
    app = PanelHMI(ventana)
    ventana.mainloop()
