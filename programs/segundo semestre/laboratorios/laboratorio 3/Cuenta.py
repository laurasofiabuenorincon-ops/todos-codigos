class Cuenta:
  def __init__(self, numero_cuenta, referencia_usuario, saldo):
    self.numero_cuenta = numero_cuenta
    self.saldo = 0
    self.referencia_usuario = referencia_usuario


  def getNumero_cuenta(self):
    return self.numero_cuenta
  def getReferencia_usuario(self):
    return self.referencia_usuario
  def getSaldo(self):
    return self.saldo

  def setNumero_cuenta(self, numero_cuenta):	
    self.numero_cuenta = numero_cuenta
  def setReferencia_usuario(self, referencia_usuario):
    self.referencia_usuario = referencia_usuario
  def setSaldo(self, saldo):
    self.saldo = saldo