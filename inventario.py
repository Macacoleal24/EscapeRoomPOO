class Inventario:
    def __init__(self):
        self.objetos = []

    def agregar_objeto(self, objeto):
        self.objetos.append(objeto)
        print(f"Guardaste {objeto.nombre} en tu mochila")

    def listar(self):
        if not self.objetos:
            print("Tu mochila está vacía.")
        for objeto in self.objetos:
            objeto.examinar()

