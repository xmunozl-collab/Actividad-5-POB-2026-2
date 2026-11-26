import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from huesped import Huesped
from utilidades import centrar_ventana


class VentanaIngreso(tk.Toplevel):
    def __init__(self, padre, hotel, numero_habitacion):
        super().__init__(padre)
        self.title("Ingreso")
        self.resizable(False, False)
        self.hotel = hotel
        self.numero_habitacion = numero_habitacion

        # los componentes se organizan en una cuadricula (grid)
        tk.Label(self, text=f"Habitación: {numero_habitacion}", font=("Segoe UI", 9, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w", padx=10, pady=(10, 3))

        tk.Label(self, text="Fecha (aaaa-mm-dd):").grid(row=1, column=0, sticky="w", padx=10, pady=3)
        self.campo_fecha = tk.Entry(self)
        self.campo_fecha.grid(row=1, column=1, sticky="ew", padx=10, pady=3)

        tk.Label(self, text="Huésped", font=("Segoe UI", 9, "bold")).grid(
            row=2, column=0, columnspan=2, sticky="w", padx=10, pady=(10, 3))

        tk.Label(self, text="Nombre:").grid(row=3, column=0, sticky="w", padx=10, pady=3)
        self.campo_nombre = tk.Entry(self)
        self.campo_nombre.grid(row=3, column=1, sticky="ew", padx=10, pady=3)

        tk.Label(self, text="Apellidos:").grid(row=4, column=0, sticky="w", padx=10, pady=3)
        self.campo_apellidos = tk.Entry(self)
        self.campo_apellidos.grid(row=4, column=1, sticky="ew", padx=10, pady=3)

        tk.Label(self, text="Doc. identidad:").grid(row=5, column=0, sticky="w", padx=10, pady=3)
        self.campo_documento = tk.Entry(self)
        self.campo_documento.grid(row=5, column=1, sticky="ew", padx=10, pady=3)

        boton_aceptar = tk.Button(self, text="Aceptar", command=self.aceptar)
        boton_aceptar.grid(row=6, column=0, sticky="ew", padx=10, pady=(10, 10))
        boton_cancelar = tk.Button(self, text="Cancelar", command=self.cancelar)
        boton_cancelar.grid(row=6, column=1, sticky="ew", padx=10, pady=(10, 10))

        centrar_ventana(self)

    # evento del boton Aceptar
    def aceptar(self):
        fecha_texto = self.campo_fecha.get().strip()
        nombre = self.campo_nombre.get().strip()
        apellidos = self.campo_apellidos.get().strip()
        documento = self.campo_documento.get().strip()

        # los campos son obligatorios
        if fecha_texto == "" or nombre == "" or apellidos == "" or documento == "":
            messagebox.showerror("Error", "Todos los campos son obligatorios", parent=self)
            return

        try:
            fecha = datetime.strptime(fecha_texto, "%Y-%m-%d").date()
        except ValueError:
            messagebox.showerror("Error", "La fecha no está en el formato solicitado", parent=self)
            return

        try:
            numero_documento = int(documento)
        except ValueError:
            numero_documento = 0
        if numero_documento <= 0:
            messagebox.showerror("Error", "El documento de identidad debe ser un número entero positivo", parent=self)
            return

        # se registra el huesped en la habitacion
        huesped = Huesped(nombre, apellidos, numero_documento)
        huesped.fecha_ingreso = fecha
        habitacion = self.hotel.obtener_habitacion(self.numero_habitacion)
        habitacion.huesped = huesped
        habitacion.disponible = False

        messagebox.showinfo("Mensaje", "El huésped ha sido registrado", parent=self)
        self.destroy()

    # evento del boton Cancelar
    def cancelar(self):
        self.destroy()
