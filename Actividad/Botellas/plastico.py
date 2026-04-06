from botella import Botella

class Plastico(Botella):
    def __init__(self, material, capacidad, forma, reutilizar):
        super().__init__(material, capacidad, forma)
        self.reutilizar = reutilizar

    def __str__(self):
        return f"{super().__str__()} - Reutilizable: {self.reutilizable}"