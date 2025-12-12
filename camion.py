from camion import vehiculos 
class camion:
 def __init__(self, modelo, color, motor, puertas, pasajeros, combustible):
        super().__init__(modelo, color, motor, puertas, pasajeros, combustible)

 def tipo_seguridad(self):
        print("El camión tiene frenos de aire y control de estabilidad")

 def funcionamiento(self):
        self.arranque()
        self.acelerar()
        self.frenar()
        self.apagado()
