class Carro:

    def __init__(self,color,numero_puertas,capacidad_pasajeros):
        self.color = color
        self.numero_puertas = numero_puertas
        self.capacidad_pasajeros = capacidad_pasajeros

    def get_color(self):
        return self.color

    def get_numero_puertas(self):
        return self.numero_puertas

    def get_capacidad_pasajeros(self):
        return self.capacidad_pasajeros
    
    def __str__(self):
        return f"Color: {self.color} - Numero de puertas: {self.numero_puertas} - Capacidad de pasajeros: {self.capacidad_pasajeros}"
    
    