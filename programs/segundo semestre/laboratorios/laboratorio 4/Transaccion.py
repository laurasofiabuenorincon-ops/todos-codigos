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
class Transaccion():
  """
  Esta clase representa los atributos que necesita la transaccion para generarla.

  Args:
    numero_transaccion(str): [numero_transaccion]
    cuenta(str): [cuenta]
    monto(str): [monto]
  """
  contador_transacciones = 0

  def __init__(self, monto, cuenta):
    """
    Este método permite crear con la informacion requerida, la transaccion.

    Args:
       param1: numero_transaccion(str): [numero_transaccion]
       param2: cuenta(str): [cuenta]
       param3: monto(str): [monto]
    """
    Transaccion.contador_transacciones += 1
    self.numero_transaccion = Transaccion.contador_transacciones
    self.cuenta = cuenta
    self.monto = monto

  def getnumero_transaccion(self):
    """
    Este método permite consultar el número de transacción.

    Args:

    returns:
       numero_transaccion(str)
    """
    return self.numero_transaccion 

  def getcuenta(self):
    """
    Este método permite consultar la cuenta.

    Args:

    returns:
       cuenta(str)
    """
    return self.cuenta

  def setcuenta(self, nuevaCuenta):
    """
    Este método permite modificar la cuenta.

    Args:
       param1: cuenta: [cuenta]
    """
    self.cuenta = nuevaCuenta

  def getmonto(self):
    """
    Este método permite consultar el monto.

    Args:

    returns:
       monto(str)
    """
    return self.monto

  def setmonto(self, monto):
    """
    Este método permite modificar el numero de la transaccion.

    Args:
       param1 : numero_transaccion: [numero_transaccion]
    """
    self.monto = monto

  def realizarDeposito():
    """
    Este método realizara el deposito solicitado para el saldo de la cuenta.
    """
    pass