class VehiculoServicio:
    """
    Capa de servicio.
    Orquesta la lógica de negocio sin acoplarse a implementaciones.
    """

    def iniciar_operacion(self, vehiculo):
        vehiculo.iniciar_jornada()
        vehiculo.mover()
