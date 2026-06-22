from ArbolBinario import ArbolBinario

class Main():
    def main():
        opcion = 99
        miArbol = ArbolBinario()

        while(opcion != 0):
            opcion = int(input("MENU\n1. Agregar nodo.\n2. Recorrer InOrden.\n3. Recorrer PreOrden.\n4. Recorrer PostOrden.\n5. Buscar Nodo\n0. Salir. \n->"))
            if(opcion == 1):
                dato = int(input("Ingrese el dato del nuevo nodo: "))
                miArbol.insertarNodo(dato, miArbol.getRaiz())
            elif(opcion == 2):
                miArbol.recorrerInOrden(miArbol.getRaiz())
            elif(opcion == 3):
                miArbol.recorrerPreOrden(miArbol.getRaiz())
            elif(opcion == 4):
                miArbol.recorerPostOrden(miArbol.getRaiz())
            elif(opcion == 5):
                dato = int(input("Ingrese el dato a buscar: "))
                miArbol.buscarNodo(dato, miArbol.getRaiz())  
            elif(opcion == 0):
                print("Está saliendo de la aplicación.")
            else:
                print("Opción no válida, por favor intente de nuevo.")
    main()