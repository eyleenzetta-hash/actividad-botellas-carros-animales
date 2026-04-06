from animal import Animal

class Pez(Animal):
    def __init__(self, nombre, habitad, tamaño, sueño):
        super().__init__(nombre, habitad, tamaño)
        self.sueño = sueño

    def __str__(self):
        return f"{super().__str__()} - Los peses suelen dormir: {self.sueño}"     
