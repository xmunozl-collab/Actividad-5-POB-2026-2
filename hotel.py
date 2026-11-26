from habitacion import Habitacion


class Hotel:
    def __init__(self):
        self.lista_habitaciones = []
        # las primeras 5 habitaciones valen 120000 por dia y las otras 5, 160000
        for numero in range(1, 11):
            if numero <= 5:
                precio = 120000
            else:
                precio = 160000
            self.lista_habitaciones.append(Habitacion(numero, True, precio))

    def obtener_habitacion(self, numero):
        for habitacion in self.lista_habitaciones:
            if habitacion.numero_habitacion == numero:
                return habitacion
        return None

    def buscar_fecha_ingreso_habitacion(self, numero):
        habitacion = self.obtener_habitacion(numero)
        if habitacion is not None and habitacion.huesped is not None:
            return habitacion.huesped.fecha_ingreso.strftime("%Y-%m-%d")
        return ""

    def buscar_habitacion_ocupada(self, numero):
        habitacion = self.obtener_habitacion(numero)
        return habitacion is not None and not habitacion.disponible
