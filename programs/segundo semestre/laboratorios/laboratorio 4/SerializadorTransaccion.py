from Transaccion import Transaccion

class SerializadorTransaccion():
  def __init__(self):
    self.archivo = open("Transaccion.txt", "a")

  def getArchivo(self):
    return self.archivo

  def escribirArchivo(self,texto):
    self.archivo = open("Transaccion.txt", "a")
    self.archivo.write(texto)
    self.archivo.close()

  def sobreEscribirArchivo(self,texto):
    self.archivo = open("Transaccion.txt", "w")
    self.archivo.write(texto)
    self.archivo.close() 

  def leerArchivo(self):
    monto = 0 # cuando i = 0
    cuenta = ""# cuando i = 1
    numero_transaccion = 0 # cuando i = 2
    listaTransaccion = []
    i = 0
    self.archivo = open("Transaccion.txt", "r")
    for linea in self.archivo: 
          if i == 0:
            monto = int(linea.strip())
            i += 1
          elif i == 1:
            cuenta = linea.strip()
            i += 1
          else:
            numero_transaccion = int(linea.strip())
            i = 0
          
            miTransaccion= Transaccion(monto, cuenta)
            listaTransaccion.append(miTransaccion)
            self.archivo.close()
            return listaTransaccion