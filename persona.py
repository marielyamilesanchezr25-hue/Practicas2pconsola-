class Persona:
    def __init__(self, name, anio_nacimiento, anio_actual):
        self.name = name
        self.anio_nacimiento = anio_nacimiento
        self.anio_actual = anio_actual

    def calcularedad(self):
        return self.anio_actual - self.anio_nacimiento
    def mostrar(self):
        print(f"nombre: {self.name}")
        print(f"edad: {self.calcularedad()}")
        print(f"anio de nacimiento: {self.anio_nacimiento}")
        print(f"anio actual: {self.anio_actual}")
        