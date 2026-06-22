from Corresponsal import Corresponsal
import datetime

class main():
    def main():
        opcion = 999
        miCorresponsal = Corresponsal("ivan", "gallego", "1095178181", "3146642706", "ivan@gmail.com", "harold", "10 #3-12")
        while opcion != 0:
          opcion = int(input("MENU CORRESPONSAL\n1. Inicar sesion\n0. Salir\n-> "))
          if (opcion == 1):
            corresponsal = None
            nombre_corresponsal = input("Ingrese su nombre de Corresponsal: ")
            for i in [miCorresponsal]:
              if i.getNombre() == nombre_corresponsal:
                corresponsal = i

            if corresponsal is not None:
              opcion=999
              while (opcion != 0):
                  opcion = int(input("MENU PRINCIPAL\n1. Crear cliente\n2. Elimina cliente\n3. Crear cuenta\n4. Eliminar cuenta\n5. Realizar deposito\n6. Realizar retiro\n7. Generar analisis\n8. Generar reporte\n0. Salir\n-> "))
                  if (opcion == 1):
                    corresponsal.crear_cliente()
                  elif (opcion == 2):
                    corresponsal.eliminar_cliente()
                  elif (opcion == 3):
                    corresponsal.crear_cuenta()
                  elif (opcion == 4):
                    corresponsal.eliminar_cuenta()
                  elif (opcion == 5):
                    corresponsal.realizarDeposito()
                  elif (opcion == 6):
                    corresponsal.realizarRetiro()
                  elif (opcion == 7):
                    corresponsal.generarAnalisis()
                  elif (opcion == 8):
                    corresponsal.generarReporte()
                  elif (opcion == 0):
                      print("Bye")
                  else:
                    print("Opcion no valida, intente denuevo")  
            else:
              print('no es un corresponsal')

          elif (opcion == 0):
            print("Saliendo...")

          else:
            print("Opcion invalida")
    main()