import tkinter as tk
from tkinter import messagebox, simpledialog
from ventana_habitaciones import VentanaHabitaciones
from ventana_salida import VentanaSalida
from utilidades import centrar_ventana


class VentanaPrincipalHotel(tk.Tk):
    def __init__(self, hotel):
        super().__init__()
        self.title("Hotel")
        self.resizable(False, False)
        self.hotel = hotel

        # barra de menu con dos opciones
        barra_menu = tk.Menu(self)
        menu_opciones = tk.Menu(barra_menu, tearoff=0)
        menu_opciones.add_command(label="Consultar habitaciones", command=self.consultar_habitaciones)
        menu_opciones.add_command(label="Salida de huéspedes", command=self.salida_huespedes)
        barra_menu.add_cascade(label="Menú", menu=menu_opciones)
        self.config(menu=barra_menu)

        tk.Label(self, text="Hotel", font=("Segoe UI", 12, "bold")).place(x=20, y=40, width=240, height=30)
        tk.Label(self, text="Seleccione una opción del menú").place(x=20, y=80, width=240, height=23)

        centrar_ventana(self, 280, 380)

    # opciones del menu
    def consultar_habitaciones(self):
        VentanaHabitaciones(self, self.hotel)

    def salida_huespedes(self):
        # cuadro de dialogo de entrada de datos
        texto = simpledialog.askstring("Salida de huéspedes", "Ingrese número de habitación", parent=self)
        if texto is None:
            return  # se cancelo el cuadro de dialogo

        try:
            numero = int(texto)
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de número", parent=self)
            return

        if numero < 1 or numero > 10:
            messagebox.showerror("Error", "El número de habitación debe estar entre 1 y 10", parent=self)
        elif self.hotel.buscar_habitacion_ocupada(numero):
            VentanaSalida(self, self.hotel, numero)
        else:
            messagebox.showerror("Error", "La habitación ingresada no ha sido ocupada", parent=self)
