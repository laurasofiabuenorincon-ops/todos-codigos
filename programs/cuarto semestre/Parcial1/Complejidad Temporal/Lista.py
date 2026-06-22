def ordenarLista(self, listaDesordenada):

    bandera = False #1
    for i in range(len(listaDesordenada) - 1): #2n - 1 = 3n -1
        bandera = True #1n
        for j in range(len(listaDesordenada) - 1 - i):  # 2n - 1 = 3n(elevado a 2) - 1n
            if listaDesordenada[j] > listaDesordenada[j + 1]:  #1n
                aux = 0 #1
                aux = listaDesordenada[j] #1
                listaDesordenada[j] = listaDesordenada[j + 1] #1
                listaDesordenada[j + 1] = aux #1
                bandera = False #1
    
        if bandera:  #1
            break #1

    texto = "" #1
    for k in listaDesordenada: #2n + 2
        texto = texto + " -> " + str(k) #1n
    #Tn() = 3n+3

    print("La lista en la pasada " + str(i) + " es:" + texto) #1

    return listaDesordenada #1

#Tn()=9n(a la 2)+
#
#Tn()= 4n(a la 2)+6n+5