class Proceso:
  def __init__(self): # Constructor
      self.datos = [] #atributo

  def ingresar(self, valor):
      if len(self.datos) < 12:
          self.datos.append(valor)
          print("Valor ingresado correctamente.")
      else:
          print("No hay espacio disponible para ingresar más valores.")

  def remover(self, cantidad):
      if not self.datos:
          print("No hay datos en la estructura.")
          return

      if cantidad > len(self.datos):
          cantidad = len(self.datos)

      valores = []
      for i in range(cantidad):
          valores.append(self.datos.pop(0))

      print(f"Valores removidos: {valores}")