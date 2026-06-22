from datetime import datetime


class Reporte():
  def __init__(self):
     self.fecha = datetime.now()

  def generarReporte(self, listaCuentas):
    totalCuentas = len(listaCuentas)
    print("el numero total de cuentas es:",totalCuentas)
    print("Informacion de cuentas ")
    for Cuenta in listaCuentas:
      cedula=Cuenta.getReferencia_usuario()
      print("numero de cuenta es: ",Cuenta.getNumero_cuenta())
      print("saldo de la cuenta es: ",Cuenta.getSaldo())
      print("cedula del cliente es: **{}".format(cedula))