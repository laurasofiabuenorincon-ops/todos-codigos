def Ordenarlista(self, listaDesordenada):
    bandera = False              # 1 

    for i in range(len(listaDesordenada)-1):  # (2n - 1) operaciones -> se repite (n - 1) veces
        bandera = True            # (1) * (n - 1) -> n - 1

        for j in range(len(listaDesordenada)-1-i):  # (2n - 1) operaciones -> se repite (n - 1) veces
            if(listaDesordenada[j] > listaDesordenada[j+1]):  
                aux = 0                       # (4n² - 4n + 2)
                bandera = False               # (4n² - 4n + 2)
                aux = listaDesordenada[j]     # (4n² - 4n + 2)
                listaDesordenada[j] = listaDesordenada[j+1]  # (8n² - 8n + 2)
                listaDesordenada[j+1] = aux   # (4n² - 4n + 2)

        if (bandera == True):     # 1 operación
            break               

        texto = ''                # 1 operación

        for k in listaDesordenada:          # (2n + 2) operaciones -> se repite (n - 1) veces
            texto = texto +" -> "+ str(k)   # (3n) operaciones -> se repite (n - 1) veces

        # Impresión del estado de la lista
        print("La lista en la pasada "+ str(i) +" es: "+ texto)  # 3 

    return listaDesordenada       # 1