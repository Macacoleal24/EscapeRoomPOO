from enum import nonmember

from inventario import Inventario

class Jugador:
    def __init__(self, nombre,  habitacion_inicial):
        self.nombre = nombre
        self.habitacion = habitacion_inicial #tiene una ubicación
        self.inventario = Inventario() # tiene un inventario

    def moverse(self,direccion):
        self.habitacion = self.habitacion.salidas[direccion]
        self.habitacion.describir()
    
    def tomar(self, numero):
        objeto = self.habitacion.sacar_objeto(numero)
        self.inventario.agregar_objeto(objeto)