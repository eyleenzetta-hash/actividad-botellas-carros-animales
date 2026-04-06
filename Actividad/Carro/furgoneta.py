from carro import Carro

class Furgoneta(Carro):
    def __init__(self,color,numero_puertas,capacidad_pasajeros,sistema_ventanas):
        super().__init__(color,numero_puertas,capacidad_pasajeros)
        self.sistema_ventanas = sistema_ventanas

    def __str__(self):
        return f"{super().__str__()} - La furgoneta cuenta con: {self.sistema_ventanas}"    