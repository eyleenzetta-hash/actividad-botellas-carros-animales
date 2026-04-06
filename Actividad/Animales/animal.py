class Animal():
    def __init__(self, nombre, habitad, tamaño):
        self.nombre = nombre
        self.habitad = habitad
        self.tamaño = tamaño

    def get_nombre(self):
        return self.nombre

    def get_habitad(self):
        return self.habitad

    def get_tamaño(self):
        return self.tamaño

    def __str__(self):
        return f"Nombre: {self.nombre} - Habitad: {self.habitad} - Tamaño: {self.tamaño}"
         