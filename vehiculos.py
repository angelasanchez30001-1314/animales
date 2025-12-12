class vehiculo:
    def __init__(self, modelo, color, motor, numero_de_puertas, capacidad_de_pasajeros, tipo_de_combustible):
        self.modelo = modelo
        self.color = color
        self.motor = motor
        self.numero_de_puertas = numero_de_puertas
        self.capacidad_de_pasajeros = capacidad_de_pasajeros
        self.tipo_de_combustible = tipo_de_combustible

    # METODOS
    def arranque(self):
        print("El vehículo arrancó")

    def apagado(self):
        print("El vehículo se apagó")

    def acelerar(self):
        print("El vehículo está acelerando")

    def frenar(self):
        print("El vehículo está frenando")

    def sistema_direccion(self):
        print("El sistema de dirección está correcto")

    def climatizacion(self):
        print("La climatización está activada")

    def luces(self):
        print("Las luces se han encendido")

    def sistema_de_ventanas(self):
        print("Las ventanas se bajan")

    def sistema_de_espejos(self):
        print("Los espejos se ajustan")

    def mostrar_info(self):
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Motor: {self.motor}")
        print(f"Número de puertas: {self.numero_de_puertas}")
        print(f"Capacidad de pasajeros: {self.capacidad_de_pasajeros}")
        print(f"Tipo de combustible: {self.tipo_de_combustible}")
            
 #clase hija 1
class carro(vehiculo):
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

#clase hija 2
class camion(vehiculo):
    def __init__(self, modelo, color, motor, puertas, pasajeros, combustible):
        super().__init__(modelo, color, motor, puertas, pasajeros, combustible)

    def tipo_seguridad(self):
        print("El camión tiene frenos de aire y control de estabilidad")

    def funcionamiento(self):
        self.arranque()
        self.acelerar()
        self.frenar()
        self.apagado()

#clase hija 3 
class vans(vehiculo):
    def __init__(self, modelo, color, motor, puertas, pasajeros, combustible):
        super().__init__(modelo, color, motor, puertas, pasajeros, combustible)

    def tipo_seguridad(self):
        print("La van tiene ABS y asistencia de frenado")

    def funcionamiento(self):
        self.arranque()
        self.acelerar()
        self.frenar()
        self.apagado()

#programa principal
carro1 = carro("BMW z4", "morado", "3.0 turbo", 2, 2, "gasolina")
camion1 = camion("chevrolet FVZ 34T", "blanco", "6 cilindros", 2, 3, "diesel")
vans1 = vans("chevrolet n400 cargo", "negro", "4 cilindros", 4, 6, "gasolina")

print("-----carro-----:")

carro1.mostrar_info()
carro1.funcionamiento()

print("--------camion--------:")

camion1.mostrar_info()
camion1.funcionamiento()


print("--------vans----------:")

vans1.mostrar_info()
vans1.funcionamiento()
                    
    
            
       