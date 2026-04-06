from animal import Animal

class Caballo(Animal):
    def __init__(self, nombre, habitad, tamaño, interaccion_social):
        super().__init__(nombre, habitad, tamaño)
        self.interaccion_social = interaccion_social

    def __str__(self):
        return F"{super().__str__()} - Los cabllos suelen ser: {self.interaccion_social}"     