from Cuenta import Cuenta
from Analizador import Analizador

class Reporte(Cuenta):
    def __init__(self, fecha_importada):
        self.fecha = fecha_importada

    def generarReporte(self, Listacuentas):
        for Cuenta in Listacuentas:
            if len(Cuenta.getnumero_cuenta()) >=4:
                digitos_4_2 = Cuenta.getnumero_cuenta()[-4:]
            else:
                digitos_4_2 = Cuenta.getcedula_cliente()

            print("Número de cuenta ****{}, cédula del cliente ****{}".format(digitos_4_2))