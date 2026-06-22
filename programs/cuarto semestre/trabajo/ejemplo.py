def ordenarlista(self, lista): #10n+8
    #bucle que controla las pasadas (desde el segundo elemento hasta el final)
    for i in range(1, len(lista)): #2n+2 = 5n+2
        j = 1 #1n
        aux = lista[i] #2n
        #bucle que realiza comparaciones hacia atras
        while(j > 0 and aux < lista[j-1]): #n+1 = 5n+1
            #realiza la insercion a la izquierda
            lista[j] = lista[j-1]#3n
            j -=1#1n
        #realiza la insercion a la derecha
        lista[j] = aux #2
        #muestra el estado de la lista tras cada pasada
        print(f'pasada {i}: {lista}')#2
    return lista #1

#Tn()=10n+8 - complejidad temporal
#O(1)