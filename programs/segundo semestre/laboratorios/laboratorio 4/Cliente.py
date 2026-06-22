#Documentación
__author__ = "Ivansito y Laurita"
__copyright__ = "Copyright 2023, Ivansito y Laura"
__credits__ = ["Ivansito y Laurita"]
__lisenses__ = "GPL 1.0"
__version__ = "0.1.1"
__maintainer__ = "Ivansito y Laurita"
__email__ = "jainer.gallego@correounivalle.edu.co, bueno.laura@correounivalle.edu.co"
__status__ = "Pruebas"

from Usuario import Usuario


class Cliente(Usuario):
  """
  Esta clase representan los atributos que necesita el cliente para acceder.
  Y hereda de la clase Usuario.

  Atributos:
    nombre(str): [nombre]
    apellido(str): [apellido]
    cedula(str): [cedula]
    telofono(str): [telefono]
    correo(str): [correo]
  """
  def __init__(self, nombre, apellido, cedula, telefono, correo):
    """
    Este método permite crear con la informacion del cliente.

    Args:
       param1: nombre(str): [nombre]
       param2: apellido(str): [apellido]
       param3: cedula(str): [cedula]
       param4: telefono(str): [telefono]
       param5: correo(str): [correo]
    """
    super().__init__(nombre, apellido, cedula, telefono, correo)
      