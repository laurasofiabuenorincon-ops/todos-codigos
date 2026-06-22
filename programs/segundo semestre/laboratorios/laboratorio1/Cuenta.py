class Cuenta():
    def __init__(self, numero_cuenta, cedula_cliente, saldo ):
        self.numero_cuenta = numero_cuenta
        self.cedula_cliente = cedula_cliente
        self.saldo = saldo

    def getnumero_cuenta(self):
        return self.numero_cuenta
    def getcedula_cliente(self):
        return self.cedula_cliente
    def getsaldo(self):
        return self.saldo
    
    def setnumero_cuenta(self, numero_cuenta ):
        self.numero_cuenta = numero_cuenta

    def setcedula_cliente(self, cedula_cliente):
        self.cedula_cliente = cedula_cliente

    def setsaldo(self, saldo):
        self.saldo = saldo
 
    def Crear_cuenta(self, listaCuentas):
        Cuenta_1 = None
        numero_cuenta = input("Ingrese el numero que quiere para su cuenta: ")
        cedula_cliente = input("Ingresa la cedula del cliente: ")
        saldo = 0  
        cuenta = Cuenta(numero_cuenta, cedula_cliente, saldo)
        listaCuentas.append(cuenta)
        print("Cuenta creada con exito!!!\n")