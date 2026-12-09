import os
import tkinter as tk
from tkinter import messagebox, scrolledtext


class ItemAgenda:
    """Modelo de un registro dentro de la libreta en texto plano."""

    DELIM = ";"

    def __init__(self, titular: str, numero: str):
        self.titular = titular.strip()
        self.numero = numero.strip()

    def serializar(self) -> str:
        return f"{self.titular}{self.DELIM}{self.numero}\n"

    @classmethod
    def parsear(cls, fila: str):
        datos = fila.strip().split(cls.DELIM)
        if len(datos) == 2 and datos[0].strip():
            return cls(datos[0], datos[1])
        return None


class RepositorioTexto:
    """Administra la lectura y escritura de registros en un archivo .txt."""

    def __init__(self, archivo_datos: str = "agenda_crud.txt"):
        self.archivo_datos = archivo_datos
        if not os.path.exists(self.archivo_datos):
            with open(self.archivo_datos, "w", encoding="utf-8"):
                pass

    def _cargar_filas(self) -> list[ItemAgenda]:
        items: list[ItemAgenda] = []
        with open(self.archivo_datos, "r", encoding="utf-8") as flujo:
            for fila in flujo:
                obj = ItemAgenda.parsear(fila)
                if obj is not None:
                    items.append(obj)
        return items

    def _guardar_filas(self, items: list[ItemAgenda]) -> None:
        with open(self.archivo_datos, "w", encoding="utf-8") as flujo:
            for obj in items:
                flujo.write(obj.serializar())

    def crear_registro(self, titular: str, numero: str) -> tuple[bool, str]:
        titular_limpio = titular.strip()
        numero_limpio = numero.strip()
        if not titular_limpio or not numero_limpio:
            return False, "Completa ambos campos antes de guardar."

        for actual in self._cargar_filas():
            if actual.titular.lower() == titular_limpio.lower():
                return False, f"'{titular_limpio}' ya está registrado; usa Update para editarlo."

        with open(self.archivo_datos, "a", encoding="utf-8") as flujo:
            flujo.write(ItemAgenda(titular_limpio, numero_limpio).serializar())
        return True, f"Registro '{titular_limpio}' añadido."

    def consultar_registros(self, criterio: str = "") -> list[ItemAgenda]:
        todos = self._cargar_filas()
        clave = criterio.strip().lower()
        if not clave:
            return todos
        return [obj for obj in todos if clave in obj.titular.lower()]

    def actualizar_registro(self, objetivo: str, titular_nuevo: str, numero_nuevo: str) -> tuple[bool, str]:
        buscado = objetivo.strip()
        t_nuevo = titular_nuevo.strip()
        n_nuevo = numero_nuevo.strip()

        if not buscado or not t_nuevo or not n_nuevo:
            return False, "Indica el registro a buscar y los valores actualizados."

        coleccion = self._cargar_filas()
        modificado = False
        for obj in coleccion:
            if obj.titular.lower() == buscado.lower():
                obj.titular = t_nuevo
                obj.numero = n_nuevo
                modificado = True
                break

        if not modificado:
            return False, f"No existe un registro llamado '{buscado}'."

        self._guardar_filas(coleccion)
        return True, f"Registro '{buscado}' actualizado."

    def borrar_registro(self, objetivo: str) -> tuple[bool, str]:
        buscado = objetivo.strip()
        if not buscado:
            return False, "Escribe el nombre del registro que deseas eliminar."

        previos = self._cargar_filas()
        restantes = [obj for obj in previos if obj.titular.lower() != buscado.lower()]

        if len(restantes) == len(previos):
            return False, f"No se encontró '{buscado}' en el archivo."

        self._guardar_filas(restantes)
        return True, f"Registro '{buscado}' eliminado."


class VistaCRUD:
    """Formulario gráfico con acciones Create, Read, Update y Delete."""

    def __init__(self, master: tk.Tk, repo: RepositorioTexto):
        self.master = master
        self.repo = repo
        self.master.title("CRUD Archivo de Texto - Agenda")
        self.master.geometry("480x420")
        self._armar_controles()
        self.ejecutar_read()

    def _armar_controles(self):
        bloque_entradas = tk.Frame(self.master, padx=15, pady=12)
        bloque_entradas.pack(fill="x")

        tk.Label(bloque_entradas, text="Nombre:").grid(row=0, column=0, sticky="w", pady=4)
        self.caja_titular = tk.Entry(bloque_entradas, width=32)
        self.caja_titular.grid(row=0, column=1, padx=8, pady=4)

        tk.Label(bloque_entradas, text="Teléfono:").grid(row=1, column=0, sticky="w", pady=4)
        self.caja_numero = tk.Entry(bloque_entradas, width=32)
        self.caja_numero.grid(row=1, column=1, padx=8, pady=4)

        bloque_acciones = tk.Frame(self.master, padx=15, pady=6)
        bloque_acciones.pack()

        tk.Button(bloque_acciones, text="Create", width=10, command=self.ejecutar_create).grid(
            row=0, column=0, padx=4
        )
        tk.Button(bloque_acciones, text="Read", width=10, command=self.ejecutar_read).grid(
            row=0, column=1, padx=4
        )
        tk.Button(bloque_acciones, text="Update", width=10, command=self.ejecutar_update).grid(
            row=0, column=2, padx=4
        )
        tk.Button(bloque_acciones, text="Delete", width=10, command=self.ejecutar_delete).grid(
            row=0, column=3, padx=4
        )

        bloque_visor = tk.Frame(self.master, padx=15, pady=8)
        bloque_visor.pack(fill="both", expand=True)

        tk.Label(bloque_visor, text="Contenido de agenda_crud.txt:").pack(anchor="w")
        self.visor = scrolledtext.ScrolledText(bloque_visor, height=11, width=52)
        self.visor.pack(fill="both", expand=True, pady=(4, 0))

        self.barra_estado = tk.Label(self.master, text="Listo", anchor="w", padx=15, pady=6)
        self.barra_estado.pack(fill="x")

    def _refrescar_visor(self, listado: list[ItemAgenda]):
        self.visor.delete("1.0", tk.END)
        if not listado:
            self.visor.insert(tk.END, "(Sin registros para mostrar)\n")
            return
        for idx, obj in enumerate(listado, start=1):
            self.visor.insert(tk.END, f"{idx}. Nombre: {obj.titular} | Teléfono: {obj.numero}\n")

    def ejecutar_create(self):
        ok, aviso = self.repo.crear_registro(self.caja_titular.get(), self.caja_numero.get())
        self.barra_estado.config(text=aviso)
        if ok:
            messagebox.showinfo("Create", aviso)
            self.caja_titular.delete(0, tk.END)
            self.caja_numero.delete(0, tk.END)
            self.ejecutar_read()
        else:
            messagebox.showwarning("Create", aviso)

    def ejecutar_read(self):
        resultados = self.repo.consultar_registros(self.caja_titular.get())
        self._refrescar_visor(resultados)
        self.barra_estado.config(text=f"Total mostrados: {len(resultados)}")

    def ejecutar_update(self):
        nom = self.caja_titular.get()
        tel = self.caja_numero.get()
        ok, aviso = self.repo.actualizar_registro(nom, nom, tel)
        self.barra_estado.config(text=aviso)
        if ok:
            messagebox.showinfo("Update", aviso)
            self.ejecutar_read()
        else:
            messagebox.showwarning("Update", aviso)

    def ejecutar_delete(self):
        nom = self.caja_titular.get()
        ok, aviso = self.repo.borrar_registro(nom)
        self.barra_estado.config(text=aviso)
        if ok:
            messagebox.showinfo("Delete", aviso)
            self.caja_titular.delete(0, tk.END)
            self.caja_numero.delete(0, tk.END)
            self.ejecutar_read()
        else:
            messagebox.showwarning("Delete", aviso)


if __name__ == "__main__":
    raiz = tk.Tk()
    almacen = RepositorioTexto("agenda_crud.txt")
    interfaz = VistaCRUD(raiz, almacen)
    raiz.mainloop()
