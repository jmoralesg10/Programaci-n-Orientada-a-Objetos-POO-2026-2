
from enum import Enum
import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog


class TipoCargo(Enum):
    DIRECTIVO = "DIRECTIVO"
    ESTRATÉGICO = "ESTRATÉGICO"
    OPERATIVO = "OPERATIVO"


class TipoGénero(Enum):
    MASCULINO = "MASCULINO"
    FEMENINO = "FEMENINO"


class Empleado:
    def __init__(
        self,
        nombre: str,
        apellidos: str,
        cargo: TipoCargo,
        género: TipoGénero,
        salario_día: float,
        días_trabajados: int,
        otros_ingresos: float,
        pagos_salud: float,
        aporte_pensiones: float,
    ):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.género = género
        self.salario_día = salario_día
        self.días_trabajados = días_trabajados
        self.otros_ingresos = otros_ingresos
        self.pagos_salud = pagos_salud
        self.aporte_pensiones = aporte_pensiones

    def calcular_nómina(self) -> float:
        return (
            (self.salario_día * self.días_trabajados)
            + self.otros_ingresos
            - self.pagos_salud
            - self.aporte_pensiones
        )


class ListaEmpleados:
    def __init__(self):
        self.lista: list[Empleado] = []
        self.total_nómina: float = 0.0

    def agregar_empleado(self, empleado: Empleado):
        self.lista.append(empleado)

    def calcular_total_nómina(self) -> float:
        self.total_nómina = sum(emp.calcular_nómina() for emp in self.lista)
        return self.total_nómina

    def obtener_matriz(self) -> list[tuple[str, str, str]]:
        self.calcular_total_nómina()
        return [
            (emp.nombre, emp.apellidos, f"{emp.calcular_nómina():.2f}")
            for emp in self.lista
        ]

    def convertir_texto(self) -> str:
        texto = ""
        for emp in self.lista:
            texto += (
                f"Nombre = {emp.nombre}\n"
                f"Apellidos = {emp.apellidos}\n"
                f"Cargo = {emp.cargo.value}\n"
                f"Género = {emp.género.value}\n"
                f"Salario = ${emp.salario_día}\n"
                f"Días trabajados = {emp.días_trabajados}\n"
                f"Otros ingresos = ${emp.otros_ingresos}\n"
                f"Pagos saludo = ${emp.pagos_salud}\n"
                f"Aportes pensiones = ${emp.aporte_pensiones}\n"
                "----------\n"
            )
        total = self.calcular_total_nómina()
        texto += f"Total nómina = ${total:.2f}\n----------\n"
        return texto


class VentanaAgregarEmpleado(tk.Toplevel):
    def __init__(self, parent, lista_empleados: ListaEmpleados):
        super().__init__(parent)
        self.lista = lista_empleados
        self.title("Agregar Empleado")
        self.geometry("340x430")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        frame = tk.Frame(self, padx=15, pady=15)
        frame.pack(fill="both", expand=True)

        campos = [
            ("Nombre:", "campo_nombre"),
            ("Apellidos:", "campo_apellidos"),
            ("Salario por día:", "campo_salario_dia"),
            ("Otros ingresos:", "campo_otros_ingresos"),
            ("Pagos por salud:", "campo_aportes_salud"),
            ("Aportes pensiones:", "campo_pensiones"),
        ]

        row = 0
        tk.Label(frame, text="Nombre:").grid(row=row, column=0, sticky="w", pady=4)
        self.campo_nombre = tk.Entry(frame, width=18)
        self.campo_nombre.grid(row=row, column=1, pady=4)

        row += 1
        tk.Label(frame, text="Apellidos:").grid(row=row, column=0, sticky="w", pady=4)
        self.campo_apellidos = tk.Entry(frame, width=18)
        self.campo_apellidos.grid(row=row, column=1, pady=4)

        row += 1
        tk.Label(frame, text="Cargo:").grid(row=row, column=0, sticky="w", pady=4)
        self.campo_cargo = ttk.Combobox(
            frame, values=["Directivo", "Estratégico", "Operativo"], state="readonly", width=15
        )
        self.campo_cargo.current(0)
        self.campo_cargo.grid(row=row, column=1, pady=4)

        row += 1
        tk.Label(frame, text="Género:").grid(row=row, column=0, sticky="w", pady=4)
        self.var_genero = tk.StringVar(value="Masculino")
        gen_frame = tk.Frame(frame)
        gen_frame.grid(row=row, column=1, sticky="w", pady=4)
        tk.Radiobutton(gen_frame, text="Masculino", variable=self.var_genero, value="Masculino").pack(anchor="w")
        tk.Radiobutton(gen_frame, text="Femenino", variable=self.var_genero, value="Femenino").pack(anchor="w")

        row += 1
        tk.Label(frame, text="Salario por día:").grid(row=row, column=0, sticky="w", pady=4)
        self.campo_salario_dia = tk.Entry(frame, width=18)
        self.campo_salario_dia.grid(row=row, column=1, pady=4)

        row += 1
        tk.Label(frame, text="Días trabajados al mes:").grid(row=row, column=0, sticky="w", pady=4)
        self.var_dias = tk.IntVar(value=30)
        self.campo_numero_dias = tk.Spinbox(frame, from_=1, to=31, textvariable=self.var_dias, width=6)
        self.campo_numero_dias.grid(row=row, column=1, sticky="w", pady=4)

        row += 1
        tk.Label(frame, text="Otros ingresos:").grid(row=row, column=0, sticky="w", pady=4)
        self.campo_otros_ingresos = tk.Entry(frame, width=18)
        self.campo_otros_ingresos.grid(row=row, column=1, pady=4)

        row += 1
        tk.Label(frame, text="Pagos por salud:").grid(row=row, column=0, sticky="w", pady=4)
        self.campo_aportes_salud = tk.Entry(frame, width=18)
        self.campo_aportes_salud.grid(row=row, column=1, pady=4)

        row += 1
        tk.Label(frame, text="Aportes pensiones:").grid(row=row, column=0, sticky="w", pady=4)
        self.campo_pensiones = tk.Entry(frame, width=18)
        self.campo_pensiones.grid(row=row, column=1, pady=4)

        row += 1
        btn_frame = tk.Frame(frame)
        btn_frame.grid(row=row, column=0, columnspan=2, pady=15)
        tk.Button(btn_frame, text="Agregar", width=12, command=self.añadir_empleado).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Borrar", width=12, command=self.limpiar_campos).pack(side="left", padx=5)

    def limpiar_campos(self):
        for entry in (
            self.campo_nombre,
            self.campo_apellidos,
            self.campo_salario_dia,
            self.campo_otros_ingresos,
            self.campo_aportes_salud,
            self.campo_pensiones,
        ):
            entry.delete(0, tk.END)
        self.var_dias.set(1)

    def añadir_empleado(self):
        cargo_map = {
            "Directivo": TipoCargo.DIRECTIVO,
            "Estratégico": TipoCargo.ESTRATÉGICO,
            "Operativo": TipoCargo.OPERATIVO,
        }
        tipo_c = cargo_map.get(self.campo_cargo.get(), TipoCargo.OPERATIVO)
        tipo_g = TipoGénero.MASCULINO if self.var_genero.get() == "Masculino" else TipoGénero.FEMENINO

        try:
            nombre = self.campo_nombre.get().strip()
            apellidos = self.campo_apellidos.get().strip()
            if not nombre or not apellidos:
                raise ValueError("Campo nulo")

            salario_dia = float(self.campo_salario_dia.get().strip())
            dias = int(self.var_dias.get())
            if dias < 1 or dias > 31:
                raise ValueError("Días fuera de rango")
            otros_ingresos = float(self.campo_otros_ingresos.get().strip())
            pagos_salud = float(self.campo_aportes_salud.get().strip())
            aporte_pensiones = float(self.campo_pensiones.get().strip())

            emp = Empleado(
                nombre, apellidos, tipo_c, tipo_g,
                salario_dia, dias, otros_ingresos, pagos_salud, aporte_pensiones,
            )
            self.lista.agregar_empleado(emp)
            messagebox.showinfo("Mensaje", "El empleado ha sido agregado", parent=self)
            self.limpiar_campos()
        except Exception:
            messagebox.showerror("Error", "Campo nulo o error en formato de numero", parent=self)


class VentanaNómina(tk.Toplevel):
    def __init__(self, parent, lista_empleados: ListaEmpleados):
        super().__init__(parent)
        self.lista = lista_empleados
        self.title("Nómina de Empleados")
        self.geometry("380x270")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        frame = tk.Frame(self, padx=15, pady=15)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="Lista de empleados:").pack(anchor="w", pady=(0, 6))

        area_tabla = tk.Text(frame, font=("Courier", 10), height=8, width=42)
        encabezado = f"{'NOMBRE':<12} {'APELLIDOS':<14} {'SUELDO':>10}\n"
        separador = "-" * 38 + "\n"
        area_tabla.insert(tk.END, encabezado + separador)

        for nombre, apellidos, sueldo in self.lista.obtener_matriz():
            area_tabla.insert(tk.END, f"{nombre[:12]:<12} {apellidos[:14]:<14} {sueldo:>10}\n")

        area_tabla.config(state="disabled")
        area_tabla.pack(pady=4)

        total_nomina = self.lista.calcular_total_nómina()
        tk.Label(
            frame,
            text=f"Total nómina mensual = ${total_nomina:.2f}",
            font=("Arial", 10, "bold"),
        ).pack(anchor="w", pady=(10, 0))


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.empleados = ListaEmpleados()
        self.title("Nómina")
        self.geometry("280x380")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        barra_menu = tk.Menu(self)
        menu_opciones = tk.Menu(barra_menu, tearoff=0)
        menu_opciones.add_command(label="Agregar empleado", command=self.abrir_agregar_empleado)
        menu_opciones.add_command(label="Calcular nómina", command=self.abrir_calcular_nomina)
        menu_opciones.add_separator()
        menu_opciones.add_command(label="Guardar archivo", command=self.guardar_archivo)

        barra_menu.add_cascade(label="Menú", menu=menu_opciones)
        self.config(menu=barra_menu)

        # Botones visibles en ventana por si la barra de menú de macOS queda oculta o en segundo plano
        panel = tk.Frame(self, padx=20, pady=30)
        panel.pack(fill="both", expand=True)
        tk.Label(panel, text="Gestión de Nómina", font=("Arial", 12, "bold")).pack(pady=(0, 20))
        tk.Button(panel, text="Agregar empleado", width=20, command=self.abrir_agregar_empleado).pack(pady=6)
        tk.Button(panel, text="Calcular nómina", width=20, command=self.abrir_calcular_nomina).pack(pady=6)
        tk.Button(panel, text="Guardar archivo", width=20, command=self.guardar_archivo).pack(pady=6)

    def abrir_agregar_empleado(self):
        VentanaAgregarEmpleado(self, self.empleados)

    def abrir_calcular_nomina(self):
        VentanaNómina(self, self.empleados)

    def guardar_archivo(self):
        directorio = filedialog.askdirectory(
            parent=self, title="Seleccione carpeta para guardar Nómina.txt"
        )
        if directorio:
            try:
                contenido = self.empleados.convertir_texto()
                ruta_archivo = os.path.join(directorio, "Nómina.txt")
                with open(ruta_archivo, "w", encoding="utf-8") as f:
                    f.write(contenido)
                nombre_dir = os.path.basename(directorio) or directorio
                mensaje = f"El archivo de la nómina Nómina.txt se ha creado en {nombre_dir}"
                messagebox.showinfo("Mensaje", mensaje, parent=self)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo guardar el archivo: {e}", parent=self)


if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop()
