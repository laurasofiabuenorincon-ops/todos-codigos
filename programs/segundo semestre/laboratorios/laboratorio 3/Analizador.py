from datetime import datetime


class Analizador():
  def __init__(self):
    self.fecha = datetime.now()

  def getFecha(self):
    return self.fecha

  def promedioCuentas(self, listaCuentas):
    acumulador = 0
    for Cuenta in listaCuentas:
      saldo = Cuenta.getSaldo()
      acumulador = acumulador + saldo
    promedio = acumulador / len(listaCuentas)
    print("El promedio del saldo es: {} fecha: {}".format(
        promedio, self.getFecha()))
