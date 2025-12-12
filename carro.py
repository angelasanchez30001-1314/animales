#clase hija 1
from carro import vehiculos
class carro:
 def __init__(self, modelo, color, motor, puertas, pasajeros, combustible):
        super().__init__(modelo, color, motor, puertas, pasajeros, combustible)

 def tipo_seguridad(self):
        print("El carro tiene frenos ABS")

 def funcionamiento(self):
        # llamar a los métodos del propio objeto
        self.arranque()
        self.acelerar()
        self.frenar()
        self.apagado()