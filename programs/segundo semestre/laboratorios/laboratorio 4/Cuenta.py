#Documentación
__author__ = "Ivansito y Laurita"
__copyright__ = "Copyright 2023, Ivansito y Laura"
__credits__ = ["Ivansito y Laurita"]
__lisenses__ = "GPL 1.0"
__version__ = "0.1.1"
__maintainer__ = "Ivansito y Laurita"
__email__ = "jainer.gallego@correounivalle.edu.co, bueno.laura@correounivalle.edu.co"
__status__ = "Pruebas"

#Clase:
class Cuenta:
  """
  Esta clase representa los atributos que necesita la cuenta para crearla.

  Atributos:
  numero_cuenta(str): [numero_cuenta]
  referencia_usuario(str): [referencia_usuario]
  saldo(str): [saldo]
  """
  def __init__(self, numero_cuenta, referencia_usuario, saldo):
    """
    Este método permite crear con la informacion requerida, la cuenta.

    Args:
       param1: numero_cuenta(str): [numero_cuenta]
       param2: referencia_usuario(str): [referencia_usuario]
       param3: saldo(str): [saldo]
    """
    self.numero_cuenta = numero_cuenta
    self.saldo = 0
    self.referencia_usuario = referencia_usuario


  def getNumero_cuenta(self):
    """
    Este método permite consultar el número de cuenta.

    Args:

    returns:
       numero_cuenta(str)
    """
    return self.numero_cuenta
  def getReferencia_usuario(self):
    """
    Este método permite consultar la referencia del usuario.

    Args:

    returns:
       referencia_usuario(str)
    """
    return self.referencia_usuario
  def getSaldo(self):
    """
    Este método permite consultar el saldo.

    Args:

    returns:
       saldo(str)
    """
    return self.saldo

  def setNumero_cuenta(self, numero_cuenta):	
    """
    Este método permite modificar el numero de la cuenta.

    Args:
      param1: numero_cuenta(str): [numero_cuenta]
    """
    self.numero_cuenta = numero_cuenta
  def setReferencia_usuario(self, referencia_usuario):
    """
    Este método permite modificar la referencia del usuario.

    Args:
      param1: referencia_usuario(str): [referencia_usuario]
    """
    self.referencia_usuario = referencia_usuario
  def setSaldo(self, saldo):
    """
    Este método permite modificar el saldo.

    Args:
      param1: saldo(str): [saldo]
    """
    self.saldo = saldo