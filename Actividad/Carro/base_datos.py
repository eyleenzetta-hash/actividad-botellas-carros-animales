class Base_datos:
    def __init__(self):
        self.base_datos = []

    def guardar_datos(self,base_dato):
        self.dase_dato.append(base_dato)

    def ver_datos(self):
        if not self.base_dato:
            print(f"No hat datos")

        else:
            for i, b in enumerate(self.base_datos):
                print(i,b)

    def eliminar_datos(self,pocicion):
        if 0 <= pocicion < len(self.base_dato):
            self.base_batos.pop(pocicion)

        else:
            print("Pocicion invalidad")

        return None    