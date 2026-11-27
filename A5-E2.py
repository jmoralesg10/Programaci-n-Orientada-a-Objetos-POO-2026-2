from datetime import datetime
import tkinter as tk
from tkinter import messagebox, simpledialog


class Huésped:
    """Modela un huésped que ocupa una habitación del hotel."""

    def __init__(self, nombres: str, apellidos: str, documento_identidad: int):
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento_identidad = documento_identidad
        self.fecha_ingreso: datetime | None = None
        self.fecha_salida: datetime | None = None

    def set_fecha_ingreso(self, fecha: datetime):
        self.fecha_ingreso = fecha

    def get_fecha_ingreso(self) -> datetime | None:
        return self.fecha_ingreso

    def set_fecha_salida(self, fecha: datetime):
        self.fecha_salida = fecha

    def get_fecha_salida(self) -> datetime | None:
        return self.fecha_salida

    def obtener_días_alojamiento(self) -> int:
        if self.fecha_ingreso is None or self.fecha_salida is None:
            return 0
        diferencia = self.fecha_salida - self.fecha_ingreso
        return diferencia.days


class Habitación:
    """Modela una habitación del hotel con número, disponibilidad y tarifa diaria."""

    def __init__(self, número_habitación: int, disponible: bool, precio_día: float):
        self.número_habitación = número_habitación
        self.disponible = disponible
        self.precio_día = precio_día
        self.huésped: Huésped | None = None

    def get_número_habitación(self) -> int:
        return self.número_habitación

    def get_disponible(self) -> bool:
        return self.disponible

    def set_disponible(self, disponible: bool):
        self.disponible = disponible

    def get_precio_día(self) -> float:
        return self.precio_día

    def get_huésped(self) -> Huésped | None:
        return self.huésped

    def set_huésped(self, huésped: Huésped | None):
        self.huésped = huésped


class Hotel:
    """Contiene las 10 habitaciones del hotel y operaciones de consulta/ocupación."""

    def __init__(self):
        self.lista_habitaciones: list[Habitación] = []
        for num in range(1, 6):
            self.lista_habitaciones.append(Habitación(num, True, 120000.0))
        for num in range(6, 11):
            self.lista_habitaciones.append(Habitación(num, True, 160000.0))

    def buscar_fecha_ingreso_habitación(self, número: int) -> str:
        for hab in self.lista_habitaciones:
            if hab.get_número_habitación() == número and hab.get_huésped() is not None:
                fecha = hab.get_huésped().get_fecha_ingreso()
                if fecha is not None:
                    return fecha.strftime("%Y/%m/%d")
        return ""

    def buscar_habitación_ocupada(self, número: int) -> bool:
        for hab in self.lista_habitaciones:
            if hab.get_número_habitación() == número and not hab.get_disponible():
                return True
        return False


class VentanaIngreso(tk.Toplevel):
    """Ventana para registrar el ingreso de un huésped a una habitación disponible."""

    def __init__(self, parent, hotel: Hotel, número_habitación_reservada: int):
        super().__init__(parent)
        self.hotel = hotel
        self.número_habitación_reservada = número_habitación_reservada
        self.title("Ingreso")
        self.geometry("320x260")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        frame = tk.Frame(self, padx=12, pady=12)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text=f"Habitación: {self.número_habitación_reservada}",
            font=("Arial", 10, "bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))

        tk.Label(frame, text="Fecha (aaaa-mm-dd):").grid(row=1, column=0, sticky="w", pady=3)
        self.campo_fecha_ingreso = tk.Entry(frame, width=16)
        self.campo_fecha_ingreso.grid(row=1, column=1, sticky="ew", pady=3)

        tk.Label(frame, text="Huésped", font=("Arial", 10, "bold")).grid(
            row=2, column=0, columnspan=2, sticky="w", pady=(6, 2)
        )

        tk.Label(frame, text="Nombre:").grid(row=3, column=0, sticky="w", pady=3)
        self.campo_nombre = tk.Entry(frame, width=16)
        self.campo_nombre.grid(row=3, column=1, sticky="ew", pady=3)

        tk.Label(frame, text="Apellidos:").grid(row=4, column=0, sticky="w", pady=3)
        self.campo_apellidos = tk.Entry(frame, width=16)
        self.campo_apellidos.grid(row=4, column=1, sticky="ew", pady=3)

        tk.Label(frame, text="Doc. Identidad:").grid(row=5, column=0, sticky="w", pady=3)
        self.campo_doc = tk.Entry(frame, width=16)
        self.campo_doc.grid(row=5, column=1, sticky="ew", pady=3)

        btn_frame = tk.Frame(frame)
        btn_frame.grid(row=6, column=0, columnspan=2, pady=(12, 0))
        tk.Button(btn_frame, text="Aceptar", width=11, command=self.registrar_ingreso).pack(
            side="left", padx=5
        )
        tk.Button(btn_frame, text="Cancelar", width=11, command=self.destroy).pack(
            side="left", padx=5
        )

    def registrar_ingreso(self):
        fecha_texto = self.campo_fecha_ingreso.get().strip()
        nombres = self.campo_nombre.get().strip()
        apellidos = self.campo_apellidos.get().strip()
        doc_texto = self.campo_doc.get().strip()

        if not fecha_texto or not nombres or not apellidos or not doc_texto:
            messagebox.showerror(
                "Error", "Campo nulo o error en formato de numero", parent=self
            )
            return

        try:
            fecha_dt = datetime.strptime(fecha_texto, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Mensaje", "La fecha no está en el formato solicitado", parent=self
            )
            return

        try:
            doc_num = int(doc_texto)
            if doc_num <= 0:
                raise ValueError("Documento inválido")
        except ValueError:
            messagebox.showerror(
                "Error", "Campo nulo o error en formato de numero", parent=self
            )
            return

        for idx, hab in enumerate(self.hotel.lista_habitaciones):
            if hab.get_número_habitación() == self.número_habitación_reservada:
                nuevo_huésped = Huésped(nombres, apellidos, doc_num)
                nuevo_huésped.set_fecha_ingreso(fecha_dt)
                hab.set_huésped(nuevo_huésped)
                hab.set_disponible(False)
                self.hotel.lista_habitaciones[idx] = hab
                break

        messagebox.showinfo("Mensaje", "El huésped ha sido registrado", parent=self)
        self.destroy()


class VentanaHabitaciones(tk.Toplevel):
    """Ventana que muestra las 10 habitaciones y su disponibilidad para seleccionar una."""

    def __init__(self, parent, hotel: Hotel):
        super().__init__(parent)
        self.hotel = hotel
        self.title("Habitaciones")
        self.geometry("760x260")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        main_frame = tk.Frame(self, padx=16, pady=14)
        main_frame.pack(fill="both", expand=True)

        grid_hab = tk.Frame(main_frame)
        grid_hab.pack(fill="x", expand=True)

        for idx, hab in enumerate(self.hotel.lista_habitaciones):
            fila = 0 if idx < 5 else 1
            col = idx % 5
            celda = tk.Frame(grid_hab, padx=10, pady=8)
            celda.grid(row=fila, column=col, sticky="nsew")
            grid_hab.columnconfigure(col, weight=1)

            estado = "Disponible" if hab.get_disponible() else "No disponible"
            tk.Label(celda, text=f"Habitación {hab.get_número_habitación()}").pack(anchor="w")
            tk.Label(celda, text=estado).pack(anchor="w")

        control_frame = tk.Frame(main_frame)
        control_frame.pack(pady=(16, 4))

        tk.Label(control_frame, text="Habitación a reservar:").pack(side="left", padx=(0, 8))
        self.var_habitación = tk.IntVar(value=1)
        spin_hab = tk.Spinbox(
            control_frame, from_=1, to=10, textvariable=self.var_habitación, width=5
        )
        spin_hab.pack(side="left", padx=(0, 14))

        tk.Button(control_frame, text="Aceptar", width=12, command=self.aceptar_habitación).pack(
            side="left"
        )

    def aceptar_habitación(self):
        try:
            num_hab = int(self.var_habitación.get())
        except ValueError:
            messagebox.showerror(
                "Error", "Campo nulo o error en formato de numero", parent=self
            )
            return

        if num_hab < 1 or num_hab > 10:
            messagebox.showinfo(
                "Mensaje", "El número de habitación debe estar entre 1 y 10", parent=self
            )
            return

        if not self.hotel.buscar_habitación_ocupada(num_hab):
            parent_win = self.master
            self.destroy()
            VentanaIngreso(parent_win, self.hotel, num_hab)
        else:
            messagebox.showinfo("Mensaje", "La habitación está ocupada", parent=self)


class VentanaSalida(tk.Toplevel):
    """Ventana para calcular días/total de alojamiento y registrar la salida del huésped."""

    def __init__(self, parent, hotel: Hotel, número_habitación: int):
        super().__init__(parent)
        self.hotel = hotel
        self.número_habitación = número_habitación
        self.posición_habitación = -1
        self.habitación_ocupada: Habitación | None = None
        self.title("Salida huéspedes")
        self.geometry("300x280")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        frame = tk.Frame(self, padx=14, pady=12)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame, text=f"Habitación: {self.número_habitación}", font=("Arial", 10, "bold")
        ).grid(row=0, column=0, sticky="w", pady=3)

        fecha_ing_str = self.hotel.buscar_fecha_ingreso_habitación(self.número_habitación)
        tk.Label(frame, text=f"Fecha de ingreso: {fecha_ing_str}").grid(
            row=1, column=0, sticky="w", pady=3
        )

        tk.Label(frame, text="Fecha de salida (aaaa-mm-dd):").grid(
            row=2, column=0, sticky="w", pady=(6, 2)
        )
        self.campo_fecha_salida = tk.Entry(frame, width=22)
        self.campo_fecha_salida.grid(row=3, column=0, sticky="ew", pady=3)

        btn_calcular = tk.Button(frame, text="Calcular", command=self.calcular_pago)
        btn_calcular.grid(row=4, column=0, sticky="ew", pady=(8, 6))

        self.lbl_dias = tk.Label(frame, text="Cantidad de días: ")
        self.lbl_dias.grid(row=5, column=0, sticky="w", pady=2)

        self.lbl_total = tk.Label(frame, text="Total: $")
        self.lbl_total.grid(row=6, column=0, sticky="w", pady=2)

        self.btn_registrar_salida = tk.Button(
            frame, text="Registrar Salida", state="disabled", command=self.registrar_salida_acción
        )
        self.btn_registrar_salida.grid(row=7, column=0, sticky="ew", pady=(10, 0))

    def calcular_pago(self):
        fecha_salida_texto = self.campo_fecha_salida.get().strip()
        try:
            fecha_salida_dt = datetime.strptime(fecha_salida_texto, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Mensaje", "La fecha no está en el formato solicitado", parent=self
            )
            return

        for idx, hab in enumerate(self.hotel.lista_habitaciones):
            if hab.get_número_habitación() == self.número_habitación and hab.get_huésped() is not None:
                self.posición_habitación = idx
                self.habitación_ocupada = hab
                huésped = hab.get_huésped()
                fecha_ingreso_dt = huésped.get_fecha_ingreso()

                if fecha_ingreso_dt is None or fecha_ingreso_dt >= fecha_salida_dt:
                    messagebox.showerror(
                        "Mensaje",
                        "La fecha de salida es menor que la de ingreso",
                        parent=self,
                    )
                    self.btn_registrar_salida.config(state="disabled")
                    return

                huésped.set_fecha_salida(fecha_salida_dt)
                días = huésped.obtener_días_alojamiento()
                valor_total = días * hab.get_precio_día()

                self.lbl_dias.config(text=f"Cantidad de días: {días}")
                self.lbl_total.config(text=f"Total: ${valor_total}")
                self.btn_registrar_salida.config(state="normal")
                break

    def registrar_salida_acción(self):
        if self.habitación_ocupada is not None and self.posición_habitación >= 0:
            self.habitación_ocupada.set_huésped(None)
            self.habitación_ocupada.set_disponible(True)
            self.hotel.lista_habitaciones[self.posición_habitación] = self.habitación_ocupada
            messagebox.showinfo(
                "Mensaje", "Se ha registrado la salida del huésped", parent=self
            )
            self.destroy()


class VentanaPrincipal(tk.Tk):
    """Ventana principal con menú para consultar habitaciones y registrar salida de huéspedes."""

    def __init__(self, hotel: Hotel):
        super().__init__()
        self.hotel = hotel
        self.title("Hotel")
        self.geometry("280x380")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        barra_menu = tk.Menu(self)
        menu_opciones = tk.Menu(barra_menu, tearoff=0)
        menu_opciones.add_command(
            label="Consultar habitaciones", command=self.abrir_consultar_habitaciones
        )
        menu_opciones.add_command(
            label="Salida de huéspedes", command=self.abrir_salida_huéspedes
        )
        barra_menu.add_cascade(label="Menú", menu=menu_opciones)
        self.config(menu=barra_menu)

        panel = tk.Frame(self, padx=20, pady=35)
        panel.pack(fill="both", expand=True)
        tk.Label(panel, text="Gestión de Hotel", font=("Arial", 12, "bold")).pack(pady=(0, 20))
        tk.Button(
            panel, text="Consultar habitaciones", width=22, command=self.abrir_consultar_habitaciones
        ).pack(pady=8)
        tk.Button(
            panel, text="Salida de huéspedes", width=22, command=self.abrir_salida_huéspedes
        ).pack(pady=8)

    def abrir_consultar_habitaciones(self):
        VentanaHabitaciones(self, self.hotel)

    def abrir_salida_huéspedes(self):
        entrada = simpledialog.askstring(
            "Salida de huéspedes", "Ingrese número de habitación", parent=self
        )
        if entrada is None:
            return
        try:
            número = int(entrada.strip())
        except ValueError:
            messagebox.showerror(
                "Error", "Campo nulo o error en formato de numero", parent=self
            )
            return

        if número < 1 or número > 10:
            messagebox.showinfo(
                "Mensaje", "El número de habitación debe estar entre 1 y 10", parent=self
            )
        elif self.hotel.buscar_habitación_ocupada(número):
            VentanaSalida(self, self.hotel, número)
        else:
            messagebox.showinfo(
                "Mensaje", "La habitación ingresada no ha sido ocupada", parent=self
            )


if __name__ == "__main__":
    hotel_app = Hotel()
    app = VentanaPrincipal(hotel_app)
    app.mainloop()
