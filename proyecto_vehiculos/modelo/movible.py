from abc import ABC, abstractmethod

class Movible(ABC):
    """
    Interfaz que obliga a implementar el método mover().
    Representa el comportamiento común de cualquier vehículo.
    """

    @abstractmethod
    def mover(self):
        pass
