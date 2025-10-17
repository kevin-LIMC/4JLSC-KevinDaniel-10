import tkinter as tk
from tkinter import ttk, messagebox
from RegistroBD import RegistroBD

class Formulario(tk.TK):

    def _init_(self):
        super()._init_()
        self.title("actividad 10 - datagrid - POO")
        self.geometry("900x520")
        self.resizable(True, True)

        self.HOST = "localhost"
        self.PORT = 3306
        self.USER = "root"
        self.PASSWORD = ""
        self.DATABASE = "PROGRAMACIONAVANZADA"

        self.repo = RegistroBD(self.HOST, self.PORT, self.USER, self.PASSWORD, self.DATABASE)

        self.crearControles()
        self.configurarTreeview()

    def crearControles(self):
        frmTop = ttk.Frame(self)
        frmTop.pack( side=tk.Top, fill=tk.X, pdx=10, pady=10)

        ttk.Label(frmTop, text="Busqueda (nombre, apellidos o telefono):").pack(side=tk.LEFT)
        self.tbBusqueda = ttk.Entry(frmTop, width =40)
        self.tbBusqueda.pack(side=tk.LEFT, padx=8)

        self.btnBuscar = ttk.Button(frmTop, text="buscar", command = self.btnBuscarClick)
        self.btnBuscar.pack(side=tk.LEFT, padx=5)

        self.btnVerTodos = ttk.Button(frmTop, text="Ver Todos", command=self.cargarRegistros)
        self.btnVerTodos.pack(side=tk.LEFT)

        frmGrid = ttk.Frame(self)
        frmGrid.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=(0,10))

        self.dgvRegistros = ttk.Treeview(frmGrid, show="headings")
        self.dgvRegistros.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        vsb = ttk.Scrollbar(frmGrid, orient="vertical", command=self.dgvRegistros.yview)
        hsb = ttk.Scrollbar(frmGrid, orient="horizontal", command=self.dgvRegistro.xview)

        self.dgvRegistrtos.configure(yscrollcommand=vsb.set, xscrollcomand=hsb.set)
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        hsb.pack(side=tk.BOTTOM, fill=tk.X)

    def configuracionTreeview(self):
        columnas = ["id", "nombre", "apellidos", "edad", "estatura", "telefono", "genero"]
        self.dgvRegistros["columns"] = columnas

        for col in columnas:
            self.dgvRegistros.heading(col, text=col)
            self.dgvRegistros.column(col, width=120, anchor=tk.W)

        self.dgvRegistros.column("id", width=60, anchor=tk.CENTER)
        self.dgvRegistros["selectmode"] = "browse"

    def limpiarTreeview(self):
        for item in self.dgvRegistros.get_children():
            self.dgvRegistros.delete(item)

    def llenarTreeview(self, filas):
        self.limpiarTreeview()
        for fila in filas:
            valores = (
                fila.get("id", ""),
                fila.get("nombre", ""),
                fila.get("apellidos", ""),
                fila.get("edad", ""),
                fila.get("estatura", ""),
                fila.get("telefono", ""),
                fila.get("genero", "")
            )
            self.dgvRegistros.insert("", tk.END, values=valores)

    def btnBuscarClick(self):
        filtro = self.tbBusqueda.get().strip()
        try: 
            if not filtro:
                resultados = self.repo.getRegistros()
            else:
                resultados = self.repo.buscarUsuarios(filtro)
            self.llenarTreeview(resultados)
            if len(resultados) == 0:
                messagebox.showinfo("sin resultados", "No se encontraron registros con ese criterio.")
        except Exception as ex:
            messagebox.showerror("Error", f"Error en la busqueda: {ex}")

    def cargarRegistros(self):
        try:
            lista= self.repo.getRegistros()
            self.llenarTreeview(lista)
        except Exception as ex:
            messagebox.showerror("Error", f"Error al cargar los registros: {ex}")

if __name__ == "__main__":
    app = Formulario()
    app.mainloop()