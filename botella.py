# Clase base
class Botella:
    def __init__(self, material, capacidad, forma, diseño, tapa, grabados):
        self.material = material
        self.capacidad = capacidad
        self.forma = forma
        self.diseño = diseño
        self.tapa = tapa
        self.grabados = grabados

    # Métodos
    def contener_liquidos(self):
        print(f"La botella de {self.material} contiene líquidos correctamente.")

    def facilitar_vertido(self):
        print("La botella facilita el vertido del líquido.")

    def cierre_hermetico(self):
        print("Cuenta con un cierre hermético.")

    def transportar(self):
        print("Es fácil de transportar.")

    def manejar(self):
        print("Se puede manejar con una sola mano.")

    def reutilizar(self):
        print("Puede reutilizarse varias veces.")

    def mostrar_info(self):
        print(f"Material: {self.material}")
        print(f"Capacidad: {self.capacidad}")
        print(f"Forma: {self.forma}")
        print(f"Diseño: {self.diseño}")
        print(f"Tapa: {self.tapa}")
        print(f"Grabados: {self.grabados}")

# Clase hija 1
class BotellaPlastica(Botella):
    def __init__(self, capacidad, forma, diseño, tapa, grabados):
        super().__init__("Plástico", capacidad, forma, diseño, tapa, grabados)

    # Polimorfismo
    def reutilizar(self):
        print(" La botella plástica puede reutilizarse pocas veces y es reciclable.")

    def compatibilidad(self):
        print(" Ideal para bebidas frías y ligeras.")

# Clase hija 2
class BotellaVidrio(Botella):
    def __init__(self, capacidad, forma, diseño, tapa, grabados):
        super().__init__("Vidrio", capacidad, forma, diseño, tapa, grabados)

    # Polimorfismo
    def reutilizar(self):
        print(" La botella de vidrio es altamente reutilizable y ecológica.")

    def compatibilidad(self):
        print(" Compatible con bebidas frías y calientes.")

# codigo principal
botella1 = BotellaPlastica("600ml", "Cilíndrica", "Transparente", "Rosca", "Lisas")
botella2 = BotellaVidrio("750ml", "Estilizada", "Verde oscuro", "Corcho", "Grabado elegante")

print("--- Información de Botella Plástica ---")
botella1.mostrar_info()
botella1.contener_liquidos()
botella1.reutilizar()
botella1.compatibilidad()

print("--- Información de Botella de Vidrio ---")
botella2.mostrar_info()
botella2.contener_liquidos()
botella2.reutilizar()
botella2.compatibilidad()
        