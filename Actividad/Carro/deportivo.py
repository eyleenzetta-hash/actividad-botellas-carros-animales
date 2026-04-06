from carro import Carro

class Deportivo(Carro):

    def __init__(self,color,numero_puertas,capacidad_pasajeros,arranque,climatizacion):
        super().__init__(color,numero_puertas,capacidad_pasajeros)
        self.arreanque = arranque
        self.climatizacion = climatizacion

    def __str__(self):
        return f"{super().__str__()} -El carro tiene arranque: {self.arreanque} - El carro tiene: {self.climatizacion}"