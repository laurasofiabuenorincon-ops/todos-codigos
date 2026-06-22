

class Insercion():
    def __init__(self):
        pass

    def ordenarLista(self, listaDesordenada):

        for i in range(1, len(listaDesordenada)): #Bucle que gestiona las pasadas n-1 y garantiza que la lista quede ordenada
            j = i
            aux = listaDesordenada[i]
            while(j > 0 and aux < listaDesordenada[j-1]): #Bucle que realiza las comparaciones hacia atras para la inserción
                listaDesordenada[j] = listaDesordenada[j-1]
                j -= 1 # j = j-1
            
            listaDesordenada[j] = aux #Aqui se realiza el intercambio

            texto = ""
            for k in listaDesordenada:
                texto = texto + " -> " + str(k)
            
            print("En Inserción, La lista en la pasada "+ str(i) +" es: "+ texto)

        return listaDesordenada