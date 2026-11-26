import tkinter as tk
from tkinter import ttk
from utilidades import centrar_ventana


class VentanaNomina(tk.Toplevel):
    def __init__(self, padre, lista):
        super().__init__(padre)
        self.title("Nómina de Empleados")
        self.resizable(False, False)
        self.lista = lista

        tk.Label(self, text="Lista de empleados:", anchor="w").place(x=20, y=10, width=200, height=23)

        # tabla con una fila por empleado
        self.tabla = ttk.Treeview(self, columns=("nombre", "apellidos", "sueldo"), show="headings")
        for columna, titulo, ancho in (("nombre", "NOMBRE", 110), ("apellidos", "APELLIDOS", 120), ("sueldo", "SUELDO", 110)):
            self.tabla.heading(columna, text=titulo)
            self.tabla.column(columna, width=ancho, anchor="w")
        self.tabla.place(x=20, y=40, width=340, height=150)
        barra = ttk.Scrollbar(self, orient="vertical", command=self.tabla.yview)
        barra.place(x=360, y=40, width=18, height=150)
        self.tabla.configure(yscrollcommand=barra.set)

        for fila in lista.obtener_matriz():
            self.tabla.insert("", tk.END, values=fila)

        # total de la nomina de la empresa
        total = lista.calcular_total_nomina()
        self.etiqueta_total = tk.Label(self, text=f"Total nómina mensual = $ {total:.2f}", anchor="w")
        self.etiqueta_total.place(x=20, y=205, width=340, height=23)

        centrar_ventana(self, 400, 245)
