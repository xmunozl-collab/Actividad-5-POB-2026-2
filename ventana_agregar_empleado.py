import tkinter as tk
from tkinter import ttk, messagebox
from empleado import Empleado, TipoCargo, TipoGenero
from utilidades import centrar_ventana


class VentanaAgregarEmpleado(tk.Toplevel):
    def __init__(self, padre, lista):
        super().__init__(padre)
        self.title("Agregar Empleado")
        self.resizable(False, False)
        self.lista = lista

        tk.Label(self, text="Nombre:", anchor="w").place(x=20, y=20, width=135, height=23)
        self.campo_nombre = tk.Entry(self)
        self.campo_nombre.place(x=160, y=20, width=120, height=23)

        tk.Label(self, text="Apellidos:", anchor="w").place(x=20, y=50, width=135, height=23)
        self.campo_apellidos = tk.Entry(self)
        self.campo_apellidos.place(x=160, y=50, width=120, height=23)

        # cargo: lista desplegable
        tk.Label(self, text="Cargo:", anchor="w").place(x=20, y=80, width=135, height=23)
        self.campo_cargo = ttk.Combobox(self, values=[c.value for c in TipoCargo], state="readonly")
        self.campo_cargo.current(0)
        self.campo_cargo.place(x=160, y=80, width=120, height=23)

        # genero: botones de radio
        tk.Label(self, text="Género:", anchor="w").place(x=20, y=110, width=135, height=23)
        self.genero = tk.StringVar(value=TipoGenero.MASCULINO.value)
        tk.Radiobutton(self, text="Masculino", variable=self.genero, value=TipoGenero.MASCULINO.value,
                       anchor="w").place(x=160, y=110, width=120, height=23)
        tk.Radiobutton(self, text="Femenino", variable=self.genero, value=TipoGenero.FEMENINO.value,
                       anchor="w").place(x=160, y=135, width=120, height=23)

        tk.Label(self, text="Salario por día:", anchor="w").place(x=20, y=170, width=135, height=23)
        self.campo_salario = tk.Entry(self)
        self.campo_salario.place(x=160, y=170, width=120, height=23)

        # dias trabajados: selector numerico de 1 a 31
        tk.Label(self, text="Días trabajados al mes:", anchor="w").place(x=20, y=200, width=135, height=23)
        self.campo_dias = tk.Spinbox(self, from_=1, to=31)
        self.campo_dias.place(x=160, y=200, width=50, height=23)

        tk.Label(self, text="Otros ingresos:", anchor="w").place(x=20, y=230, width=135, height=23)
        self.campo_otros = tk.Entry(self)
        self.campo_otros.place(x=160, y=230, width=120, height=23)

        tk.Label(self, text="Pagos por salud:", anchor="w").place(x=20, y=260, width=135, height=23)
        self.campo_salud = tk.Entry(self)
        self.campo_salud.place(x=160, y=260, width=120, height=23)

        tk.Label(self, text="Aportes pensiones:", anchor="w").place(x=20, y=290, width=135, height=23)
        self.campo_pensiones = tk.Entry(self)
        self.campo_pensiones.place(x=160, y=290, width=120, height=23)

        boton_agregar = tk.Button(self, text="Agregar", command=self.anadir_empleado)
        boton_agregar.place(x=40, y=335, width=100, height=25)
        boton_borrar = tk.Button(self, text="Borrar", command=self.borrar)
        boton_borrar.place(x=160, y=335, width=100, height=25)

        self.limpiar_campos()
        centrar_ventana(self, 310, 385)

        # ventana modal: no se puede usar la principal hasta cerrarla
        self.transient(padre)
        try:
            self.grab_set()
        except tk.TclError:
            pass

    def limpiar_campos(self):
        for campo in (self.campo_nombre, self.campo_apellidos, self.campo_salario,
                      self.campo_otros, self.campo_salud, self.campo_pensiones):
            campo.delete(0, tk.END)
        self.campo_dias.delete(0, tk.END)
        self.campo_dias.insert(0, "30")

    # evento del boton Borrar (cuadro de dialogo de confirmacion)
    def borrar(self):
        if messagebox.askyesno("Confirmación", "¿Desea borrar los datos ingresados?", parent=self):
            self.limpiar_campos()

    # evento del boton Agregar
    def anadir_empleado(self):
        nombre = self.campo_nombre.get().strip()
        apellidos = self.campo_apellidos.get().strip()
        cargo = TipoCargo(self.campo_cargo.get())
        genero = TipoGenero(self.genero.get())

        try:
            if nombre == "" or apellidos == "":
                raise ValueError("falta el nombre o los apellidos")
            salario = float(self.campo_salario.get().replace(",", "."))
            dias = int(self.campo_dias.get())
            otros = float(self.campo_otros.get().replace(",", "."))
            salud = float(self.campo_salud.get().replace(",", "."))
            pensiones = float(self.campo_pensiones.get().replace(",", "."))
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de número", parent=self)
            return

        if dias < 1 or dias > 31:
            messagebox.showerror("Error", "Los días trabajados deben estar entre 1 y 31", parent=self)
            return
        if salario < 0 or otros < 0 or salud < 0 or pensiones < 0:
            messagebox.showerror("Error", "Los valores no pueden ser negativos", parent=self)
            return

        empleado = Empleado(nombre, apellidos, cargo, genero, salario, dias, otros, salud, pensiones)
        self.lista.agregar_empleado(empleado)
        messagebox.showinfo("Mensaje", "El empleado ha sido agregado", parent=self)
        self.limpiar_campos()
