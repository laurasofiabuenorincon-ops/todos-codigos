from Cuenta import Cuenta

class Analizador(Cuenta):
    def __init__(self, fecha_Analizar):
        self.fecha = fecha_Analizar

    def promedioCuenta(self, Listacuentas, fecha_importada):
        acumulador = 0
        for Cuenta in Listacuentas:
            saldo = Cuenta.getsaldo()
            acumulador = acumulador + saldo
        promedio = acumulador / len(Listacuentas)
        print("El promedio de tu saldo es: {} fecha: {}".format(promedio, fecha_importada))