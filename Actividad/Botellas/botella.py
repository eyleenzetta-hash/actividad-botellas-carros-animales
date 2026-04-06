class Botella:
  def __init__(self, material, capacidad, forma):
    self.material = material
    self.capacidad = capacidad
    self.forma = forma

  def get_material(self):
    return self.material

  def get_capacidad(self):
    return self.capacidad

  def get_forma(self):
    return self.forma
  
  def __str__(self):
    return f"material: {self.material} - capacidad: {self.capacidad} - forma: {self.forma}"    