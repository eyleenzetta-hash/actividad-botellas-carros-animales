from animal import Animal

class Cocodrilo(Animal):
    def __init__(self, nombre, habitad, tamaño, alimentarse):
        super().__init__(nombre, habitad, tamaño)

    def __str__(self):
        return f"{super().__str__()} - Los cocodrilos suelen ser: {self.alimentarse}"    