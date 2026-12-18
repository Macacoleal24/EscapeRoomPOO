class Objeto:
    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion

    def examinar(self):
        print(f"{self.nombre}: {self.descripcion}")