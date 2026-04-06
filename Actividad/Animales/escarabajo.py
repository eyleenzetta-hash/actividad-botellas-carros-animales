from animal import Animal

class Escarabajo(Animal):
    def __init__(self, nombre, habitad, tamaño, adaptacion):
        super().__init__(nombre, habitad, tamaño)
        self.adaptacion = adaptacion

    def __str__(self):
        return f"{super().__str__()} - Los escarabajos se: {self.adaptacion}"    