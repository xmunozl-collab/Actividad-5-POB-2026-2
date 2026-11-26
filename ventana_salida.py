import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from utilidades import centrar_ventana


class VentanaSalida(tk.Toplevel):
    def __init__(self, padre, hotel, numero_habitacion):
        super().__init__(padre)
        self.title("Salida huéspedes")
        self.resizable(False, False)
        self.hotel = hotel
        self.numero_habitacion = numero_habitacion
        self.habitacion = hotel.obtener_habitacion(numero_habitacion)

        fecha_ingreso = hotel.buscar_fecha_ingreso_habitacion(numero_habitacion)

        # los componentes se organizan en una columna con grid
        tk.Label(self, text=f"Habitación: {numero_habitacion}", font=("Segoe UI", 9, "bold")).grid(
            row=0, column=0, sticky="w", padx=10, pady=(10, 3))
        tk.Label(self, text=f"Fecha de ingreso: {fecha_ingreso}").grid(row=1, column=0, sticky="w", padx=10, pady=3)
        tk.Label(self, text="Fecha de salida (aaaa-mm-dd):").grid(row=2, column=0, sticky="w", padx=10, pady=3)
        self.campo_fecha_salida = tk.Entry(self)
        self.campo_fecha_salida.grid(row=3, column=0, sticky="ew", padx=10, pady=3)

        boton_calcular = tk.Button(self, text="Calcular", command=self.calcular)
        boton_calcular.grid(row=4, column=0, sticky="ew", padx=10, pady=5)

        self.etiqueta_dias = tk.Label(self, text="Cantidad de días: ")
        self.etiqueta_dias.grid(row=5, column=0, sticky="w", padx=10, pady=3)
        self.etiqueta_total = tk.Label(self, text="Total: $")
        self.etiqueta_total.grid(row=6, column=0, sticky="w", padx=10, pady=3)

        # el boton de registrar salida empieza deshabilitado
        self.boton_registrar = tk.Button(self, text="Registrar salida", state="disabled", command=self.registrar_salida)
        self.boton_registrar.grid(row=7, column=0, sticky="ew", padx=10, pady=(5, 10))

        centrar_ventana(self)

    # evento del boton Calcular
    def calcular(self):
        # cada vez que se calcula se deshabilita el boton hasta validar la fecha
        self.boton_registrar.config(state="disabled")
        self.etiqueta_dias.config(text="Cantidad de días: ")
        self.etiqueta_total.config(text="Total: $")

        try:
            fecha_salida = datetime.strptime(self.campo_fecha_salida.get().strip(), "%Y-%m-%d").date()
        except ValueError:
            messagebox.showerror("Error", "La fecha no está en el formato solicitado", parent=self)
            return

        huesped = self.habitacion.huesped
        # la fecha de salida tiene que ser mayor a la de ingreso
        if fecha_salida <= huesped.fecha_ingreso:
            messagebox.showerror("Error", "La fecha de salida debe ser mayor que la fecha de ingreso", parent=self)
            return

        huesped.fecha_salida = fecha_salida
        dias = huesped.obtener_dias_alojamiento()
        total = dias * self.habitacion.precio_dia
        self.etiqueta_dias.config(text=f"Cantidad de días: {dias}")
        self.etiqueta_total.config(text=f"Total: ${total:.0f}")
        self.boton_registrar.config(state="normal")

    # evento del boton Registrar salida
    def registrar_salida(self):
        # la habitacion queda sin huesped y disponible
        self.habitacion.huesped = None
        self.habitacion.disponible = True
        messagebox.showinfo("Mensaje", "Se ha registrado la salida del huésped", parent=self)
        self.destroy()
