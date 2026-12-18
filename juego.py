class Juego:
    def __init__(self, jugador):
        self.jugador = jugador

    def elegir(self, cantidad):
        respuesta = input("Número: ")
        if respuesta.isdigit() and 1 <= int(respuesta) <= cantidad:
            return int(respuesta)
        print("Opción inválida")
        return None

    def tomar_objeto(self):
        objetos = self.jugador.habitacion.objetos
        if not objetos:
            print("No hay nada que tomar aquí")
            return
        for i, objeto in enumerate(objetos, start=1):
            print(f"{i}. {objeto.nombre}")
        numero = self.elegir(len(objetos))
        if numero:
            self.jugador.tomar(numero)

    def moverse(self):
        direcciones = list(self.jugador.habitacion.salidas)
        for i, direccion in enumerate(direcciones, start=1):
            print(f"{i}. {direccion}")
        numero = self.elegir(len(direcciones))
        if numero:
            self.jugador.moverse(direcciones[numero - 1])

    def iniciar(self):
        self.jugador.habitacion.describir()
        while True:
            print("\n1. Mirar  2. Tomar objeto  3. Moverse  4. Ver mochila  0. Salir")
            opcion = input("¿Qué haces? ")
            if opcion == "1":
                self.jugador.habitacion.describir()
            elif opcion == "2":
                self.tomar_objeto()
            elif opcion == "3":
                self.moverse()
            elif opcion == "4":
                self.jugador.inventario.listar()
            elif opcion == "0":
                print("Te rindes... la casa te atrapa para siempre.")
                break
            else:
                print("Opción inválida")