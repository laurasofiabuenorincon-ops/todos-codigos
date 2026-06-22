from Cuenta import Cuenta

class Transaccion(Cuenta):
    def __init__(self, numero_cuenta, cedula_cliente, saldo):
        super().__init__(numero_cuenta, cedula_cliente, saldo)
        self.numero_transaccion = 0

    def getnumero_transaccion(self):
        return self.numero_transaccion 
    
    def realizarDeposito(slef, Listacuentas):
        encontrado = False
        numero_cuenta = input("Ingrese el numero de cuenta para realizar el deposito: ")
        
        for Cuenta in Listacuentas:
            if(numero_cuenta == Cuenta.getnumero_cuenta()):
                encontrado = True
                monto=int(input("Ingrese el monto a depositar {}: ".format(Cuenta.getnumero_cuenta())))
                saldo_nuevo = int(Cuenta.getsaldo())
                saldo_nuevo2 = saldo_nuevo + monto
                Cuenta.setsaldo(saldo_nuevo2)
                print("Se ha depositado {} en tu cuenta {}".format(monto, Cuenta.getnumero_cuenta()))
            break
        if (encontrado== False):
            print("Cuenta no encontrada, Ingrese nuevamente el número de su cuenta: ")
    
    def realizarRetiro(self, Listacuentas):
        encontrado = False
        numero_cuenta = input("Ingrese el número de la cuenta al cual desea hace el retiro: ")
        
        for Cuenta in Listacuentas:
            if (numero_cuenta == Cuenta.getnumero_cuenta()):
                encontrado = True
                monto = int(input("Ingrese el monto a retirar {}: ".format(Cuenta.getnumero_cuenta())))
                saldo_nuevo = int(Cuenta.getsaldo())
            if (monto <= saldo_nuevo):
                saldo_nuevo2 = saldo_nuevo - monto
                Cuenta.setsaldo(saldo_nuevo2)
                print("Se ha retirado {} de la cuenta {}".format(monto, Cuenta.getnumero_cuenta()))
            else:
                print("No tiene suficiente dinero en su cuenta, ingrese de nuevo el monto a retirar: ")
            break
        if(encontrado== False):
            print("Cuenta no encontrada, intentelo de nuevo...")

