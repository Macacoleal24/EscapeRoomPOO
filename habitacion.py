class Habitacion:
    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion
        self.objetos = []   # tiene objetos
        self.salidas = {}   # tiene salidas a otras habitaciones

    def agregar_objeto(self, objeto):
        self.objetos.append(objeto)

    def sacar_objeto(self, numero):
        return self.objetos.pop(numero - 1)

    def conectar(self, direccion, otra_habitacion):
        self.salidas[direccion] = otra_habitacion

    def describir(self):
        print(f"\n=== {self.nombre} ===")
        print(self.descripcion)
        if self.objetos:
            nombres = [objeto.nombre for objeto in self.objetos]
            print("Ves:", ", ".join(nombres))
        print("Salidas:", ", ".join(self.salidas))