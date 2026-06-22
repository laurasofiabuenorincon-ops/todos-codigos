#Documentacion 
__author__ = "Ivansito y Laurita"
__copyright__ = "Copyright 2023, Ivansito y Laura"
__credits__ = ["Ivansito y Laurita"]
__lisenses__ = "GPL 1.0"
__version__ = "0.1.1"
__maintainer__ = "Ivansito y Laurita"
__email__ = "jainer.gallego@correounivalle.edu.co, bueno.laura@correounivalle.edu.co"
__status__ = "Pruebas"

from datetime import datetime


class Reporte():
  """
  Esta clase representa los atributos que necesita el reporte para generarlo.
  Y se importa el datetime para poder obtener la fecha actual.
  """
  def __init__(self):
     """
     Inicializa un objeto de la clase Reporte con la fecha actual.
     """
     self.fecha = datetime.now()

  def generarReporte(self, listaCuentas):
    """
    Genera un reporte de las cuentas de un cliente.
    Args:
      param1: listaCuentas(list): [listaCuentas]
    """
    totalCuentas = len(listaCuentas)
    print("el numero total de cuentas es:",totalCuentas)
    print("Informacion de cuentas ")
    for Cuenta in listaCuentas:
      cedula=Cuenta.getReferencia_usuario()
      print("numero de cuenta es: ",Cuenta.getNumero_cuenta())
      print("saldo de la cuenta es: ",Cuenta.getSaldo())
      print("cedula del cliente es: **{}".format(cedula))