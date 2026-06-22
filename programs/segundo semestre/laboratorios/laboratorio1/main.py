from Cuenta import Cuenta
from Transaccion import Transaccion
from Analizador import Analizador
from Reporte import Reporte
import datetime

class main():

  def main():
    listaCuentas = []
    opcion = 999
    miCuenta = Cuenta(111, 1095178181, 0)
    miTransaccion = Transaccion(111, 1095178181, 0)
    fecha_importada = datetime.datetime.now()
    miAnalizador = Analizador(fecha_importada)
    miReporte = Reporte(fecha_importada)

    while (opcion != 0):
      opcion = int(
          input(
              "MENU PRINCIPAL\n1. Agregar cuenta\n2. Realizar transaccion\n3. Realizar retiro\n4. Realizar analisis\n5. Realizar reporte\n0. Salir\n-> "
          ))
      if (opcion == 1):
        miCuenta.Crear_cuenta(listaCuentas)
      elif (opcion == 2):
        miTransaccion.realizarDeposito(listaCuentas)
      elif (opcion == 3):
        miTransaccion.realizarRetiro(listaCuentas)
      elif (opcion == 4):
        miAnalizador.promedioCuentas(listaCuentas, fecha_importada)
      elif (opcion == 5):
        miReporte.generarReporte(listaCuentas)
        miAnalizador.promedioCuentas(listaCuentas, fecha_importada)
      elif (opcion == 0):
        print("Bye")
      else:
        print("Opcion no valida, intente denuevo")

  main()