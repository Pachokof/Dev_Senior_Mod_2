class Motor:
    """
    Clase Motor.
    Se usa en composición: un vehículo NO puede existir sin motor.
    """

    def __init__(self, tipo: str, potencia: int):
        self.tipo = tipo
        self.potencia = potencia
