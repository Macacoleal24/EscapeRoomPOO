from habitacion import Habitacion
import jugador
from objeto import Objeto
from jugador import Jugador

print("=== ESCAPE ROOM ===")
print("Despiertas en una casa desconocida. La puerta principal está cerrada.")

sala = Habitacion("Sala", "Un sillón viejo y un reloj detenido a las 3:15.")
cocina = Habitacion("Cocina", "Huele a café frío. Hay un cajón entreabierto.")
sotano = Habitacion("Sótano", "Está oscuro y huele a humedad.")

sala.conectar("norte", cocina)
cocina.conectar("sur", sala)
cocina.conectar("abajo", sotano)
sotano.conectar("arriba", cocina)

sala.agregar_objeto(Objeto("una nota arrugada", "Dice: 'La hora del reloj abre algo'."))
cocina.agregar_objeto(Objeto("una llave oxidada", "Pequeña, con el número 3 grabado."))

jugador = Jugador("Maximo", sala)
jugador.tomar(1)
jugador.moverse("norte")
jugador.inventario.listar()