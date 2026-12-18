from habitacion import Habitacion
from objeto import Objeto

print("=== ESCAPE ROOM ===")
print("Despiertas en una casa desconocida. La puerta principal está cerrada.")

sala = Habitacion("Sala", "Un sillón viejo y un reloj detenido a las 3:15.")
cocina = Habitacion("Cocina", "Huele a café frío. Hay un cajón entreabierto.")
sotano = Habitacion("Sótano", "Está oscuro y huele a humedad.")

sala.conectar("norte", cocina)
cocina.conectar("sur", sala)
cocina.conectar("abajo", sotano)
sotano.conectar("arriba", cocina)

sala.agregar_objeto(Objeto("Nota arrugada", "Dice: 'La hora del reloj abre algo'."))
cocina.agregar_objeto(Objeto("Llave oxidada", "Pequeña, con el número 3 grabado."))

sala.describir()
cocina.describir()