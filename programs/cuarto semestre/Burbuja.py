

class Burbuja():
    def __init__(self):
        pass

    def ordenarLista(self, listaDesordenada):
        bandera = False
        for i in range(len(listaDesordenada)-1):
            bandera = True
            for j in range(len(listaDesordenada)-1-i):
                if(listaDesordenada[j] > listaDesordenada[j+1]): #Aqui se define el criterio de ordenamiento < DES o > ASC
                    aux = listaDesordenada[j]
                    listaDesordenada[j] = listaDesordenada[j+1]
                    listaDesordenada[j+1] = aux
                    bandera = False
            if(bandera == True):
                break

            texto = ""
            for k in listaDesordenada:
                texto = texto + " -> " + str(k)
            
            print("En Burbuja, La lista en la pasada "+ str(i) +" es: "+ texto)

        return listaDesordenada