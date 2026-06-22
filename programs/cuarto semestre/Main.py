from Burbuja import Burbuja
from Insercion import Insercion
from Seleccion import Seleccion

def imprimirLista(listaOrdenada):
    texto = ""
    for k in listaOrdenada:
        texto = texto + " -> " + str(k)
    
    print("La lista Ordenada es: "+ texto)

class Main():
    def main():

        listaDesordenada = []
        listaOrdenada = []

        tamaño = int(input("Ingrese el tamaño de la lista Desordenada: "))

        for i in range(tamaño):
            listaDesordenada.append(int(input("Ingrese el elemento "+ str(i+1) + ": ")))

        miSeleccion = Seleccion()
        listaOrdenada = miSeleccion.ordenarLista(listaDesordenada)
        imprimirLista(listaOrdenada)
        miInsercion = Insercion()
        listaOrdenada = miInsercion.ordenarLista(listaDesordenada)
        imprimirLista(listaOrdenada)
        miBurbuja = Burbuja()
        listaOrdenada = miBurbuja.ordenarLista(listaDesordenada)
        imprimirLista(listaOrdenada)

    main()