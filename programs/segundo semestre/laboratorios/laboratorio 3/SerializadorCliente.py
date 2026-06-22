from Cliente import Cliente

class SerializadorCliente():
  def __init__(self):
    self.archivo = open("Cliente.txt", "a")

  def getArchivo(self):
    return self.archivo

  def escribirArchivo(self,texto):
    self.archivo = open("Cliente.txt", "a")
    self.archivo.write(texto)
    self.archivo.close()

  def sobreEscribirArchivo(self,texto):
    self.archivo = open("Cliente.txt", "w")
    self.archivo.write(texto)
    self.archivo.close() 

  def leerArchivo(self):
    nombre = "" # cuando i = 0
    apellido = ""# cuando i = 1
    cedula = "" # cuando i = 2
    telefono = "" # cuando i = 3
    correo = "" # cuando i = 4
    listaClientes = []
    i = 0
    self.archivo = open("Cliente.txt", "r")
    for linea in self.archivo: 
          if i == 0:
            nombre = linea.strip()
            i += 1
          elif i == 1:
            apellido = linea.strip()
            i += 1
          elif i == 2:
            cedula = linea.strip()
            i += 1
          elif i == 3:
            telefono = linea.strip()
            i += 1
          else:
            correo = linea.strip()
            i = 0
            miCliente= Cliente(nombre, apellido, cedula, telefono, correo)
            listaClientes.append(miCliente)
            self.archivo.close()
            return listaClientes