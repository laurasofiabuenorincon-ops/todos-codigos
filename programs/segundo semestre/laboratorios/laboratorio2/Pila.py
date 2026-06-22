from Proceso import Proceso

class Pila(Proceso):
  def remover(self, cantidad):
      if not self.datos:
          print("No hay datos en la pila.")
          return

      if cantidad > len(self.datos):
          cantidad = len(self.datos)

      valores = []
      for _ in range(cantidad):
          valores.append(self.datos.pop())

      print(f"Valores removidos: {valores}")