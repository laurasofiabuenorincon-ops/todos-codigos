from Cola import Cola
from Pila import Pila

def menu_principal():
  cola = Cola()
  pila = Pila()

  while True:
      print("\nMENÚ PRINCIPAL")
      print("1. Administrar Cola")
      print("2. Administrar Pila")
      print("0. Salir")
      opcion = int(input("Seleccione una de las opciones: "))

      if opcion == 0:
          print("Elementos en la Cola al salir:", cola.datos)
          print("Elementos en la Pila al salir:", pila.datos)
          break
      elif opcion == 1:
          menu_cola(cola)
      elif opcion == 2:
          menu_pila(pila)
      else:
          print("Opción no válida. Intente de nuevo.")

def menu_cola(cola):
  while True:
      print("\nMENÚ COLA")
      print("1. Insertar")
      print("2. Remover")
      print("0. Regresar")
      opcion = int(input("Seleccione una de las opciones: "))

      if opcion == 0:
          break
      elif opcion == 1:
          valor = int(input("Ingrese un valor entero: "))
          cola.ingresar(valor)
      elif opcion == 2:
          cantidad = int(input("Ingrese la cantidad de valores a remover: "))
          cola.remover(cantidad)
      else:
          print("Opción no válida. Intente de nuevo.")

def menu_pila(pila):
  while True:
      print("\nMENÚ PILA")
      print("1. Insertar")
      print("2. Remover")
      print("0. Regresar")
      opcion = int(input("Seleccione una de las opciones: "))

      if opcion == 0:
          break
      elif opcion == 1:
          valor = int(input("Ingrese un valor entero: "))
          pila.ingresar(valor)
      elif opcion == 2:
          cantidad = int(input("Ingrese la cantidad de valores a remover: "))
          pila.remover(cantidad)
      else:
          print("Opción no válida. Intente de nuevo.")

menu_principal()