from botella import Botella
class BotellaPlastica(Botella):
    def __init__(self, capacidad, forma, diseño, tapa, grabados):
        super().__init__("Plástico", capacidad, forma, diseño, tapa, grabados)

    # Polimorfismo
    def reutilizar(self):
        print(" La botella plástica puede reutilizarse pocas veces y es reciclable.")

    def compatibilidad(self):
        print(" Ideal para bebidas frías y ligeras.")