from vans import vehiculos
class vans:
   def __init__(self, modelo, color, motor, puertas, pasajeros, combustible):
        super().__init__(modelo, color, motor, puertas, pasajeros, combustible)

   def tipo_seguridad(self):
        print("La van tiene ABS y asistencia de frenado")

   def funcionamiento(self):
        self.arranque()
        self.acelerar()
        self.frenar()
        self.apagado()