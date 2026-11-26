class ListaEmpleados:
    def __init__(self):
        self.lista = []
        self.total_nomina = 0

    def agregar_empleado(self, empleado):
        self.lista.append(empleado)

    def calcular_total_nomina(self):
        # se suma el sueldo mensual de cada empleado
        self.total_nomina = 0
        for empleado in self.lista:
            self.total_nomina += empleado.calcular_nomina()
        return self.total_nomina

    def obtener_matriz(self):
        # una fila por empleado: nombre, apellidos y sueldo
        datos = []
        for empleado in self.lista:
            datos.append([empleado.nombre, empleado.apellidos, f"{empleado.calcular_nomina():.2f}"])
        return datos

    def convertir_texto(self):
        texto = ""
        for e in self.lista:
            texto += (f"Nombre = {e.nombre}\n"
                      f"Apellidos = {e.apellidos}\n"
                      f"Cargo = {e.cargo.value}\n"
                      f"Género = {e.genero.value}\n"
                      f"Salario por día = ${e.salario_dia:.2f}\n"
                      f"Días trabajados = {e.dias_trabajados}\n"
                      f"Otros ingresos = ${e.otros_ingresos:.2f}\n"
                      f"Pagos por salud = ${e.pagos_salud:.2f}\n"
                      f"Aportes pensiones = ${e.aporte_pensiones:.2f}\n"
                      f"Sueldo mensual = ${e.calcular_nomina():.2f}\n"
                      "---------\n")
        texto += f"Total nómina = ${self.calcular_total_nomina():.2f}"
        return texto
