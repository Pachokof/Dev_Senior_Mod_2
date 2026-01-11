from abc import ABC, abstractmethod
from modelo.movible import Movible
from modelo.motor import Motor

class Vehiculo(ABC, Movible):
    """
    Clase abstracta Vehiculo.
    Implementa agregación con Conductor y composición con Motor.
    """

    def __init__(self, placa: str, motor: Motor):
        self.placa = placa
        self.motor = motor
        self.conductor = None  # Agregación

    def asignar_conductor(self, conductor):
        """
        Asigna un conductor al vehículo.
        """
        self.conductor = conductor

    @abstractmethod
    def iniciar_jornada(self):
        pass
