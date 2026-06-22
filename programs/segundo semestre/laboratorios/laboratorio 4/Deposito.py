#Documentación
__author__ = "Ivansito y Laurita"
__copyright__ = "Copyright 2023, Ivansito y Laura"
__credits__ = ["Ivansito y Laurita"]
__lisenses__ = "GPL 1.0"
__version__ = "0.1.1"
__maintainer__ = "Ivansito y Laurita"
__email__ = "jainer.gallego@correounivalle.edu.co, bueno.laura@correounivalle.edu.co"
__status__ = "Pruebas"

from Transaccion import Transaccion


class Deposito(Transaccion):
  """
  Esta clase representa los atributos que necesita el deposito para generarlo.
  Y hereda de la clase Transaccion.
  """
  def realizarDeposito(self, monto, cuenta):
    """
    Este método realizara el deposito solicitado para el saldo de la cuenta.

    Args:
       param1: monto(int): [monto]
       param2: cuenta(str): [cuenta]
    """
    cuenta.setSaldo(cuenta.getSaldo()+monto)
    print("El deposito se realizo con exito!!")