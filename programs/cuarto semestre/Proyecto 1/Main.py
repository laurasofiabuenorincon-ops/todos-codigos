from colaSubsidio import ColaSubsidios
import sys


def mostrar_menu():#7
    print("\n--- Menú Principal ---") # -------------> 1
    print("1. Generar Beneficiarios") # -------------> 1
    print("2. Procesar Reclamos")     # -------------> 1
    print("3. Mostrar Resumen")       # -------------> 1
    print("4. Mostrar Estado Final de la Cola")# ----> 1
    print("5. Salir")# ------------------------------> 1
    print("-----------------------")# ---------------> 1

def main():
    cola_subsidios = ColaSubsidios()#-------------------------> 1
    while True:#1 ---------------------------> se repite n+1 veces
        mostrar_menu()#-------------------------------> 7(n+1) = 7n + 7
        opcion = input("Seleccione una opción: ")#---------------->2(n+1) = 2n + 2
        print("Tamaño de opción (input):", sys.getsizeof(opcion))


        if opcion == '1':#------------->1(n+1) = 1n + 1
            cola_subsidios.generar_beneficiarios()#------------->11n + 7 * (n+1) = 18n + 7
        elif opcion == '2':#------------------->1(n+1) = 1n + 1
            cola_subsidios.procesar_reclamo()#------------->17n + 18 * (n+1) = 35n + 18
        elif opcion == '3':#------------------->1(n+1) = 1n +1
            cola_subsidios.mostrar_resumen()#2(n+1) = 2n + 2
        elif opcion == '4':#------------------->1(n+1) = 1n + 1
            cola_subsidios.mostrar_cola_final()#(4n+4) * (n+1) = 8n + 4
        elif opcion == '5':#------------------->1(n+1) = 1n+1
            print("Saliendo del programa.")#------------------->1(n+1) = 1n + 1
            break
        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")#------------------->1(n+1) = 1n+1
main()
#Temporal:
#Total de unidades temporales T(n)= 79n + 48 = O(n) = n

#Espacial:
'''Tamaño de total_personas: 28        
   Tamaño de total_dinero_entregado: 28
   Tamaño de opción (input): 42
   Tamaño de Persona: 48
   Tamaño total de cola después de generar beneficiarios: 472

   S(n) = 618 = O(n) = 1
'''