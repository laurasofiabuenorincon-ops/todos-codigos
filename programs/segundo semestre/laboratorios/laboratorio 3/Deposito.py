from Transaccion import Transaccion


class Deposito(Transaccion):
  def realizarDeposito(self, monto, cuenta):
    cuenta.setSaldo(cuenta.getSaldo()+monto)
    print("El deposito se realizo con exito!!")