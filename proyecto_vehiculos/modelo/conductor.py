class Conductor:
    """
    Representa un conductor del sistema.
    Contiene validaciones básicas de datos.
    """

    def __init__(self, nombre: str, documento: str, licencia: str):
        if not nombre or not documento or not licencia:
            raise ValueError("Todos los datos del conductor son obligatorios")

        self.nombre = nombre
        self.documento = documento
        self.licencia = licencia
