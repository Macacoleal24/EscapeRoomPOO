from habitacion import Habitacion

print("=== ESCAPE ROOM ===")
print("Te encuentras en una casa maldita, atrapado, debes de escapar para sobrevivir")

sala = Habitacion("Sala", "Un sillón viejo y un reloj que no deja de sonar pero esta detenido a las 3:15")
cocina = Habitacion("Cocina", "Una cocina con un olor extraño, hay un cuchillo en la mesa y una nevera que no abre")    

sala.describir()
cocina.describir()