def inicializar(n):  
    matriz = []  # 1 
    valor = 1  # 1 
    for i in range(n):  # 2n + 2 = 2n+3
        matriz.append([])  # 1n 
        for j in range(n):  # 2n + 2 = 2n(elevado a 2)+ 2n
            matriz[i].append(valor)  #1(n)(n) =n^2
            valor += 1  #n^2 
    return matriz  # 1 

#Tn()=4n(a la 2)+5n+3

def obtener_diagonal_principal(matriz): 
    n = len(matriz) #2
    diago_principal = [] #1
    for i in range(n): #2n+2
        for j in range(n): #2n + 2 =2n(a las 2)+2n
            if i == j: #1n
                diago_principal.append(matriz[i][j]) #1 n*n =n(a la 2)
    return diago_principal #1

#Tn()=4n(a las 2)+4n+6

def obtener_diagonal_secundaria(matriz):
    n = len(matriz) #2
    diago_secundaria = [] #1
    for i in range(n): #2n+2
        for j in range(n): #2n+2 =2n(A la 2)+2n
            if i == (n - 1 - i): #2n
                diago_secundaria.append(matriz[i][j]) #1n
    return diago_secundaria #1

#Tn()=5n(a la 2)+4n+6

def visualizar_array(array):
    for valor in array: #2n+2
        print(valor) #1n

#Tn()=3n+2

# Flujo Principal
matriz = inicializar(5) #4n(a la 2)+5n +6
print("\nDiagonal Principal") #1
diago_principal = obtener_diagonal_principal(matriz) #4n(a la 2)+4n+7
visualizar_array(diago_principal) #1
diago_secundaria = obtener_diagonal_secundaria(matriz) #5n(a la 2)+4n+7
print("\nDiagonal Secundaria") #1
visualizar_array(diago_secundaria) #3n+2

#Tn()=13n(a la 2)+19n+26 complejidad temporal
#O(n2) complejidad espacial