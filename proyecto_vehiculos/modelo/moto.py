from modelo.vehiculo import Vehiculo

class Moto(Vehiculo):
    """
    Subclase Moto.
    Regla de negocio: uso obligatorio de casco.
    """

    def __init__(self, placa, motor, casco: bool):
        super().__init__(placa, motor)
        self.casco = casco

    def iniciar_jornada(self):
        if not self.casco:
            print("No se puede iniciar jornada: casco obligatorio")
        else:
            print(f"Moto {self.placa} inicia jornada")

    def mover(self):
        print("La moto está en movimiento")
