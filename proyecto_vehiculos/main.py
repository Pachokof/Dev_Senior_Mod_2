from modelo.motor import Motor
from modelo.conductor import Conductor
from modelo.moto import Moto
from modelo.carro import Carro
from modelo.camion import Camion
from servicio.vehiculo_servicio import VehiculoServicio

def main():
    """
    Punto de entrada del sistema.
    Simula la operación básica del sistema solicitado.
    """

    servicio = VehiculoServicio()

    conductor = Conductor("Carlos Gómez", "123", "A1")

    moto = Moto("ABC123", Motor("Gasolina", 150), casco=True)
    moto.asignar_conductor(conductor)

    carro = Carro("DEF456", Motor("Gasolina", 300), revision_vigente=True)
    camion = Camion("GHI789", Motor("Diésel", 500), planilla=True, peso_carga=8000)

    for vehiculo in [moto, carro, camion]:
        servicio.iniciar_operacion(vehiculo)

if __name__ == "__main__":
    main()
