from botella import Botella
class BotellaVidrio(Botella):
    def __init__(self, capacidad, forma, diseño, tapa, grabados):
        super().__init__("Vidrio", capacidad, forma, diseño, tapa, grabados)

    # Polimorfismo
    def reutilizar(self):
        print(" La botella de vidrio es altamente reutilizable y ecológica.")

    def compatibilidad(self):
        print(" Compatible con bebidas frías y calientes.")