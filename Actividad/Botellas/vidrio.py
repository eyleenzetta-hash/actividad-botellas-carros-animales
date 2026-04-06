from botella import Botella
class Vidrio(Botella):
  def __init__(self, material, capacidad, forma, recistencia, cierre):
    super().__init__(material, capacidad, forma)
    self.recistencia = recistencia
    self.cierre = cierre

  def __str__(self):
    return f"{super().__str__()} - Resistencia: {self.recistencia} - Cierre: ´{self.cierre}" 