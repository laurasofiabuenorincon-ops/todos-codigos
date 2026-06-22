

class Seleccion():
    def __init__(self):
        pass

    def ordenarLista(self, listaDesordenada):

        for i in range(len(listaDesordenada)-1): #Bucle que maneja las pasadas hasta n-1 garantizando que la lista quede ordenada
            indiceMenor = i
            for j in range(i+1, len(listaDesordenada)): #Bucle que realiza las comparaciones buscando el elemento menor
                if(listaDesordenada[j] < listaDesordenada[indiceMenor]): #Aqui se define el criterio de ordenamiento < ASC o > DES
                    indiceMenor = j
            
            if(i != indiceMenor): #Aqui se realiza el intercambio si el elemento menor no está en la posición correcta
                aux = listaDesordenada[i]
                listaDesordenada[i] = listaDesordenada[indiceMenor]
                listaDesordenada[indiceMenor] = aux

            texto = ""
            for k in listaDesordenada:
                texto = texto + " -> " + str(k)
            
            print("En Selección, La lista en la pasada "+ str(i) +" es: "+ texto)

        return listaDesordenada