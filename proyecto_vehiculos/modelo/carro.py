from modelo.vehiculo import Vehiculo

class Carro(Vehiculo):
    """
    Subclase Carro.
    Regla de negocio: revisión técnico-mecánica vigente.
    """

    def __init__(self, placa, motor, revision_vigente: bool):
        super().__init__(placa, motor)
        self.revision_vigente = revision_vigente

    def iniciar_jornada(self):
        if not self.revision_vigente:
            print("No se puede iniciar jornada: revisión vencida")
        else:
            print(f"Carro {self.placa} inicia jornada")

    def mover(self):
        print("El carro está en movimiento")
