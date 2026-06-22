from Elemento import Elemento
from Camion import Camion
from Bodega import Bodega
from Flota import Flota
from GestionLogistica import GestionLogistica

def main():
    bodega = Bodega()
    flota = Flota()

    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Agregar elementos a la bodega")
        print("2. Agregar camiones a la flota")
        print("3. Distribuir carga y mostrar solución")
        print("4. Salir")
        
        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            try:
                n_elementos = int(input("Cantidad de elementos a agregar: "))
                for i in range(n_elementos):
                    print(f"\nElemento {i+1}:")
                    codigo = input("Código del elemento: ")
                    nombre = input("Nombre del elemento: ")
                    peso = float(input("Peso del elemento (kg): "))
                    valor = float(input("Valor del elemento ($): "))
                    bodega.agregar_elemento(Elemento(codigo, nombre, peso, valor))
            except ValueError:
                print("Error: Por favor ingrese valores numéricos válidos para peso y valor")

        elif opcion == "2":
            try:
                n_camiones = int(input("Cantidad de camiones a agregar: "))
                for i in range(n_camiones):
                    print(f"\nCamión {i+1}:")
                    placa = input("Placa del camión: ")
                    modelo = input("Modelo del camión: ")
                    marca = input("Marca del camión: ")
                    flota.agregar_camion(Camion(placa, modelo, marca))
            except ValueError:
                print("Error: Por favor ingrese un número válido de camiones")

        elif opcion == "3":
            if not bodega.elementos:
                print("Error: No hay elementos en la bodega")
            elif not flota.camiones:
                print("Error: No hay camiones en la flota")
            else:
                gestion = GestionLogistica(bodega, flota)
                gestion.distribuir_carga()
                gestion.mostrar_solucion()

        elif opcion == "4":
            print("¡Gracias por usar el sistema!")
            break

        else:
            print("Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    main()