from animal import Animal

class Pato(Animal):
    def __init__(self, nombre, habitad, tamaño, moverse):
        super().__init__(nombre, habitad, tamaño)
        self.moverse = moverse

    def __str__(self):
        return f"{super().__str__()} - Los patos se mueven de manera: {self.moverse}"
        