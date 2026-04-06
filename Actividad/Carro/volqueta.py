from carro import Carro

class Volqueta(Carro):
    def __init__(self,color,numero_puertas,capacidad_pasajeros,luces):
        super().__init__(color,numero_puertas,capacidad_pasajeros)
        self.luces = luces

    def __str__(self):
        return f"{super().__str__()} - La volqueta tiene: {self.luces}"
        