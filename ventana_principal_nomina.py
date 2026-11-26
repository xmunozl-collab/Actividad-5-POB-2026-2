import os
import tkinter as tk
from tkinter import filedialog, messagebox
from lista_empleados import ListaEmpleados
from ventana_agregar_empleado import VentanaAgregarEmpleado
from ventana_nomina import VentanaNomina
from utilidades import centrar_ventana


class VentanaPrincipalNomina(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Nómina")
        self.resizable(False, False)
        # lista donde se van guardando los empleados
        self.empleados = ListaEmpleados()

        # barra de menu con sus tres opciones
        barra_menu = tk.Menu(self)
        menu_opciones = tk.Menu(barra_menu, tearoff=0)
        menu_opciones.add_command(label="Agregar empleado", command=self.agregar_empleado)
        menu_opciones.add_command(label="Calcular nómina", command=self.calcular_nomina)
        menu_opciones.add_separator()
        menu_opciones.add_command(label="Guardar archivo", command=self.guardar_archivo)
        barra_menu.add_cascade(label="Menú", menu=menu_opciones)
        self.config(menu=barra_menu)

        tk.Label(self, text="Nómina de empleados", font=("Segoe UI", 12, "bold")).place(x=20, y=40, width=240, height=30)
        tk.Label(self, text="Seleccione una opción del menú").place(x=20, y=80, width=240, height=23)

        centrar_ventana(self, 280, 380)

    # opciones del menu
    def agregar_empleado(self):
        VentanaAgregarEmpleado(self, self.empleados)

    def calcular_nomina(self):
        VentanaNomina(self, self.empleados)

    def guardar_archivo(self):
        if len(self.empleados.lista) == 0:
            messagebox.showwarning("Alerta", "No hay empleados ingresados para guardar.", parent=self)
            return

        # cuadro de dialogo para elegir la carpeta
        carpeta = filedialog.askdirectory(title="Seleccione la carpeta donde se guardará el archivo")
        if not carpeta:
            return

        try:
            contenido = self.empleados.convertir_texto()
            ruta = os.path.join(carpeta, "Nómina.txt")
            with open(ruta, "w", encoding="utf-8") as archivo:
                archivo.write(contenido)
            messagebox.showinfo("Mensaje", f"El archivo de la nómina Nómina.txt se ha creado en {carpeta}", parent=self)
        except OSError:
            messagebox.showerror("Error", "No se pudo crear el archivo de la nómina.", parent=self)
