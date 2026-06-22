#Documentacion
__author__ = "Ivansito y Laurita"
__copyright__ = "Copyright 2023, Ivansito y Laura"
__credits__ = ["Ivansito y Laurita"]
__lisenses__ = "GPL 1.0"
__version__ = "0.1.1"
__maintainer__ = "Ivansito y Laurita"
__email__ = "jainer.gallego@correounivalle.edu.co, bueno.laura@correounivalle.edu.co"
__status__ = "Pruebas"

from Transaccion import Transaccion


class Retiro(Transaccion):
  """
  Esta clase representa los atributos que necesita el retiro para generarlo.
  Y hereda de la clase Transaccion.
  """
  def realizarRetiro(self, monto, cuenta):
    """
    Este método realizara el retiro solicitado para el saldo de la cuenta.

    Args:
       param1: monto(int): [monto]
    """
    if monto >= cuenta.getSaldo():
      print("No hay suficiente saldo en la cuenta")
    else:
      cuenta.setSaldo(cuenta.getSaldo()-monto)
      print("El retiro se realizo con exito!!")