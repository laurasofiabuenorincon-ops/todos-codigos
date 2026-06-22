import sys
def inicializar(n):#4n^2 + 3n + 7
    matriz = [] #1
    valor = 1 #1
    for i in range(n):#2n + 2  * n        --------------> Se repite n veces
        matriz.append([])# 1(n)= n
        for j in range(n):#         2n + 2  ------------->  * n    --------------> Se repite n veces
            matriz[i].append(valor) #1(n)(n) = n^2
            valor += 1 #1(n)(n) = n^2
    #print('Espacial',str(sys.getsizeof(matriz)))
    #print('Espacial',str(sys.getsizeof(valor)))
    return matriz #1
    


def obtener_diagonal_principal(matriz):#4n^2 +3n + 7
    n = len(matriz) #1
    diago_principal = [] #1
    for i in range(n):#   2n + 2  * n        --------------> Se repite n veces
        for j in range(n):# 2n + 2  = 2n^2 +2n + 2                           --------------> Se repite n veces
            if i == j:#1(n)(n) = n^2
                diago_principal.append(matriz[i][j])#1(n)(n) = n^2
    #print('Espacial',str(sys.getsizeof(n)))
    #print('Espacial',str(sys.getsizeof(diago_principal)))
    return diago_principal#1

def obtener_diagonal_secundaria (matriz):#4n^2 + 3n + 7
    n = len(matriz)#1
    diago_secundaria = []#1
    for i in range(n):#2n + 2                        --------------> Se repite n veces
        for j in range(n):#2n + 2                    --------------> Se repite n veces
            if j == (n-1-1):#1(n)(n)
                diago_secundaria.append(matriz[i][j])#1(n)(n)
    return diago_secundaria # 1
def visualizar_array(array):#3n + 2
    for valor in array: #2n + 2                        --------------> Se repite n veces
        print (valor)#1(n)
#Flujo Princiapl
matriz = inicializar(5)# 4n^2 + 3n + 7 + 1
print("\nDiagonal Principal")#1
diago_principal = obtener_diagonal_principal(matriz)#1 + 4n^2 + 3n + 7
visualizar_array(diago_principal)#3n + 2
diago_secundaria = obtener_diagonal_secundaria(matriz)#1 + 4n^2 + 3n + 7 + 1
print("\nDiagonal Secundaria")#1
visualizar_array(diago_secundaria)#3n + 2

#La complegidad temporal para este algortimo es de T(n) = 12n^2 + 15n + 30 = O(n) = n^2
