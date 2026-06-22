from Transaccion import Transaccion


class Retiro(Transaccion):
  def realizarRetiro(self, monto, cuenta):
    if monto >= cuenta.getSaldo():
      print("No hay suficiente saldo en la cuenta")
    else:
      cuenta.setSaldo(cuenta.getSaldo()-monto)
      print("El retiro se realizo con exito!!")