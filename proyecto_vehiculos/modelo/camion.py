from modelo.vehiculo import Vehiculo

class Camion(Vehiculo):
    """
    Subclase Camión.
    Regla de negocio: planilla y peso máximo permitido.
    """

    def __init__(self, placa, motor, planilla: bool, peso_carga: float):
        super().__init__(placa, motor)
        self.planilla = planilla
        self.peso_carga = peso_carga

    def iniciar_jornada(self):
        if not self.planilla or self.peso_carga > 10000:
            print("No se puede iniciar jornada: requisitos no cumplidos")
        else:
            print(f"Camión {self.placa} inicia jornada")

    def mover(self):
        print("El camión está en movimiento")
