#Documentación
__author__ = "Ivansito y Laurita"
__copyright__ = "Copyright 2023, Ivansito y Laura"
__credits__ = ["Ivansito y Laurita"]
__lisenses__ = "GPL 1.0"
__version__ = "0.1.1"
__maintainer__ = "Ivansito y Laurita"
__email__ = "jainer.gallego@correounivalle.edu.co, bueno.laura@correounivalle.edu.co"
__status__ = "Pruebas"

#clase:
class Usuario:
  """
  Esta clase representa los datos que el usuario debera ingresar.

  Atributos:
    nombre(str): [nombre]
    apellido(str): [apellido]
    cedula(str): [cedula]
    telefono(str): [telefono]
    correo(str): [correo]
  """
  def __init__(self, nombre, apellido, cedula, telefono, correo):
    """
    Este método permite crear instancias u objetos de la 
    clase usuario.

    Args:
       param1: nombre(str): [nombre]
       param2: apellido(str): [apellido]
       param3: cedula(str): [cedula]
       param4: telefono(str): [telefono]
       param5: correo(str): [correo]
    """
    self.nombre = nombre
    self.apellido = apellido
    self.cedula = cedula
    self.telefono = telefono
    self.correo = correo

  def getNombre(self):
    """
    Este método permite consultar el nombre de la persona.

    Args:

    returns:
       nombre(str)
    """
    return self.nombre
  def getApellido(self):
    """
    Este método permite consultar el apellido de la persona.

    Args:

    returns:
       apellido(str)
    """
    return self.apellido
  def getCedula(self):
    """
    Este método permite consultar la cédula de la persona.

    Args:

    returns:
       cedula(str)
    """
    return self.cedula
  def getTelefono(self):
    """
    Este método permite consultar el teléfono de la persona.

    Args:

    returns:
       telefono(str)
    """
    return self.telefono
  def getCorreo(self):
    """
    Este método permite consultar el correo de la persona.

    Args:

    returns:
       correo(str)
    """
    return self.correo

  def setNombre(self, nombre):
    """
    Este método permite modificar el nombre de la persona.

    Args:
      param1: nombre(str): [nombre]

    """
    self.nombre = nombre
  def setApellido(self, apellido):
    """
    Este método permite modificar el apellido de la persona.

    Args:
      param1: apellido(str): [apellido]

    """
    self.apellido = apellido
  def setCedula(self, cedula):
    """
    Este método permite modificar la cédula de la persona.

    Args:
      param1: cedula(str): [cedula]
    """
    self.cedula = cedula
  def setTelefono(self, telefono):
    """
    Este método permite modificar el teléfono de la persona.

    Args:
      param1: telefono(str): [telefono]
    """
    self.telefono = telefono
  def setCorreo(self, correo):
    """
    Este método permite modificar el correo de la persona.

    Args:
      param1: correo(str): [correo]
    """
    self.correo = correo