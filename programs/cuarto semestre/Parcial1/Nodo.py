def ordenarLista(self, listaDesordenada):

    bandera = False  # 1  (constante: asignación inicial)
    for i in range(len(listaDesordenada) - 1):  # 2n + 2 (n iteraciones del bucle externo)
        bandera = True  # 1n (se ejecuta una vez por cada iteración del bucle externo)
        
        for j in range(len(listaDesordenada) - 1 - i):  # (n - 1 - i) iteraciones en el bucle interno
            if listaDesordenada[j] > listaDesordenada[j + 1]:  # 1n (evaluación de la condición en cada iteración del bucle interno)
                aux = 0  # 1 (asignación constante)
                aux = listaDesordenada[j]  # 1 (asignación constante)
                listaDesordenada[j] = listaDesordenada[j + 1]  # 1 (asignación constante)
                listaDesordenada[j + 1] = aux  # 1 (asignación constante)
                bandera = False  # 1 (cambio de bandera al realizar un intercambio)

        if bandera:  # (se evalúa la condición para verificar si se realizó algún intercambio)
            break  # (se sale del bucle si no hubo intercambios)

        texto = ""  # 1 (inicialización de texto)
        for k in listaDesordenada:  # 2n + 2 (n iteraciones para construir el texto)
         texto = texto + " -> " + str(k)  # 1n (concatenación del texto para cada elemento)

        print("La lista en la pasada " + str(i) + " es:" + texto)  # (impresión del texto)

    return listaDesordenada  # 1 (retorno de la lista)
