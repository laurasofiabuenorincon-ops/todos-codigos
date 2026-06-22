from Corresponsal import Corresponsal

class Serializador():
  def __init__(self):
    self.archivo = open("Corresponsal.txt", "a")

  def getArchivo(self):
    return self.archivo

  def escribirArchivo(self,texto):
    self.archivo = open("Corresponsal.txt", "a")
    self.archivo.write(texto)
    self.archivo.close()

  def sobreEscribirArchivo(self,texto):
    self.archivo = open("Corresponsal.txt", "w")
    self.archivo.write(texto)
    self.archivo.close() 

  def leerArchivo(self):
    nombre = "" # cuando i = 0
    apellido = ""# cuando i = 1
    cedula = "" # cuando i = 2
    telefono = "" # cuando i = 3
    correo = "" # cuando i = 4
    nombre_corresponsal = "" # cuando i = 5
    direccion = "" # cuando i = 6
    listaCorresponsal = []
    i = 0
    self.archivo = open("Corresponsal.txt", "r")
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
          elif i == 4:
            correo = linea.strip()
            i += 1
          elif i == 5:
            nombre_corresponsal = linea.strip()
            i += 1
          else:
            direccion = linea.strip()
            i = 0
            miCorresponsal= Corresponsal(nombre, apellido, cedula, telefono, correo, nombre_corresponsal, direccion)
            listaCorresponsal.append(miCorresponsal)
            self.archivo.close()
            return listaCorresponsal