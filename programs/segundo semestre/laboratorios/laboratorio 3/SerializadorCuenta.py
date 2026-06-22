from Cuenta import Cuenta

class SerializadorCuenta():
  def __init__(self):
    self.archivo = open("Cuenta.txt", "a")

  def getArchivo(self):
    return self.archivo

  def escribirArchivo(self,texto):
    self.archivo = open("Cuenta.txt", "a")
    self.archivo.write(texto)
    self.archivo.close()

  def sobreEscribirArchivo(self,texto):
    self.archivo = open("Cuenta.txt", "w")
    self.archivo.write(texto)
    self.archivo.close() 

  def leerArchivo(self):
    numero_cuenta = "" # cuando i = 0
    referencia_usuario = ""# cuando i = 1
    saldo = 0 # cuando i = 2
    listaCuentas = []
    i = 0
    self.archivo = open("Cuenta.txt", "r")
    for linea in self.archivo: 
          if i == 0:
            numero_cuenta = linea.strip()
            i += 1
          elif i == 1:
            referencia_usuario = linea.strip()
            i += 1
          else:
            saldo = int(linea.strip())
            i = 0
            miCuenta= Cuenta(numero_cuenta, referencia_usuario, saldo)
            listaCuentas.append(miCuenta)
            self.archivo.close()
            return listaCuentas