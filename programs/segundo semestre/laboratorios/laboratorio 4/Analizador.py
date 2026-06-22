#Documentación
__author__ = "Ivansito y Laurita"
__copyright__ = "Copyright 2023, Ivansito y Laura"
__credits__ = ["Ivansito y Laurita"]
__lisenses__ = "GPL 1.0"
__version__ = "0.1.1"
__maintainer__ = "Ivansito y Laurita"
__email__ = "jainer.gallego@correounivalle.edu.co, bueno.laura@correounivalle.edu.co"
__status__ = "Pruebas"

from datetime import datetime


class Analizador():
  """
  Esta clase representa los atributos que necesita el analizador para generarlo.
  Y se importa el datetime para poder obtener la fecha actual.
  """
  def __init__(self):
    """
    Este método agrega la fecha actual a la generacion del reporte.

    Args:
       fecha(str): [fecha]
    """
    self.fecha = datetime.now()

  def getFecha(self):
    """
    Este método permite consultar la fecha actual.

    Args:

    returns:
       fecha(str)
    """
    return self.fecha

  def promedioCuentas(self, listaCuentas):
    """
    Este método permite calcular el promedio de las cuentas.

    Args:
       param1: listaCuentas(list): [listaCuentas]
    """
    acumulador = 0
    for Cuenta in listaCuentas:
      saldo = Cuenta.getSaldo()
      acumulador = acumulador + saldo
    promedio = acumulador / len(listaCuentas)
    print("El promedio del saldo es: {} fecha: {}".format(
        promedio, self.getFecha()))
