class Habitacion:
    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion

    def describir(self):
        print(f"\n === {self.nombre} ===")
        print(self.descripcion)