import tkinter as tk
from tkinter import messagebox
from ventana_ingreso import VentanaIngreso
from utilidades import centrar_ventana


class VentanaHabitaciones(tk.Toplevel):
    def __init__(self, padre, hotel):
        super().__init__(padre)
        self.title("Habitaciones")
        self.resizable(False, False)
        self.padre = padre
        self.hotel = hotel

        # las 10 habitaciones en una cuadricula de 2 filas y 5 columnas
        for i in range(10):
            habitacion = hotel.lista_habitaciones[i]
            marco = tk.Frame(self, borderwidth=2, relief="groove")
            marco.grid(row=i // 5, column=i % 5, padx=8, pady=8, ipadx=8, ipady=4)
            tk.Label(marco, text=f"Habitación {habitacion.numero_habitacion}").pack()
            if habitacion.disponible:
                tk.Label(marco, text="Disponible", fg="green").pack()
            else:
                tk.Label(marco, text="No disponible", fg="red").pack()
            tk.Label(marco, text=f"${habitacion.precio_dia:.0f} por día").pack()

        # parte de abajo: habitacion a reservar y boton aceptar (se acomodan con pack)
        panel = tk.Frame(self)
        panel.grid(row=2, column=0, columnspan=5, pady=10)
        tk.Label(panel, text="Habitación a reservar:").pack(side="left", padx=5)
        self.campo_habitacion = tk.Spinbox(panel, from_=1, to=10, width=5)
        self.campo_habitacion.pack(side="left", padx=5)
        boton_aceptar = tk.Button(panel, text="Aceptar", width=10, command=self.aceptar)
        boton_aceptar.pack(side="left", padx=10)

        centrar_ventana(self)

    # evento del boton Aceptar
    def aceptar(self):
        try:
            numero = int(self.campo_habitacion.get())
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de número", parent=self)
            return

        if numero < 1 or numero > 10:
            messagebox.showerror("Error", "El número de habitación debe estar entre 1 y 10", parent=self)
        elif self.hotel.buscar_habitacion_ocupada(numero):
            messagebox.showerror("Error", "La habitación está ocupada", parent=self)
        else:
            # se cierra esta ventana y se abre la del ingreso del huesped
            self.destroy()
            VentanaIngreso(self.padre, self.hotel, numero)
