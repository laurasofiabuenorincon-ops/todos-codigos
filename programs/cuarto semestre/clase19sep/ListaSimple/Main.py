from Lista import Lista

class Main():
    def main():
        opcion = 99
        miLista = Lista()

        while opcion !=0:
            opcion = int(input("Menu Lista Simple\n" + "1. Agregar al Inicio\n" + "2. Agregar al Final\n" +"3. Agregar Antes\n" + "4. Agregar Después de\n" + "5. Eliminar al Inicio\n" + "6. Eliminar al Final\n"  + "7. Eliminar Antes\n" + "8. Eliminar Después de\n" + "9. Imprimir lista\n" + "0.Salir\n"))
            if opcion == 1:
                dato = int(input("Ingrese un dato para la lista: "))
                miLista.agregarInicio(dato)

            elif opcion == 2:
                dato = int(input("Ingrese un dato para la lista: "))
                miLista.agregarFinal(dato)

            elif opcion == 3:
                miLista.imprimirLista()
                if miLista.getCabeza() !=None:
                    criterio = int(input("Ingrese el criterio de insercción: "))
                    dato = int(input("Ingrese un dato para la lista: "))
                    miLista.agregarAntes(dato, criterio)
                    
            elif opcion == 4:
                miLista.imprimirLista()
                criterio = int(input("Ingrese el criterio de insercción: "))
                dato = int(input("Ingrese un dato para la lista: "))
                miLista.agregarDespues(dato, criterio)    

            elif opcion == 5:
                miLista.eliminarInicio()

            elif opcion == 6:
                miLista.eliminarFinal()

            elif opcion == 7:
                miLista.imprimirLista()
                criterio = int(input("Ingrese el criterio de eliminación antes de: "))
                miLista.eliminarAntes(criterio)

            elif opcion == 8:
                miLista.imprimirLista()
                criterio = int(input("Ingrese el criterio de eliminación después de: "))
                miLista.eliminarDespues(criterio)

            elif opcion == 9:
                miLista.imprimirLista()

            elif opcion == 0:
                print("Saliendo del sistema...")
        else:
            print("Opción no válida, verifique nuevamente!")
        
    main()