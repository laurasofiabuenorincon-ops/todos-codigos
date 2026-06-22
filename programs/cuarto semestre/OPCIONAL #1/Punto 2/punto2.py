#import sys
def main():
    vector1 = [None] * 4 #2
    vector2 = [None] *4 #2
    vector3 = [None] * 4 #2
    '''print(sys.getsizeof(vector1))
    print(sys.getsizeof(vector2))
    print(sys.getsizeof(vector3))'''
    #Leer valores del usuario
    for i in range(len (vector1)): #2n+2 ------------->8n + 2 -----> se repiten n veces
        valor = int(input("Ingrese el valor () para el vector 1: ".format(i + 1))) #5(n) 
        vector1[i] = valor#1(n)
    #print(sys.getsizeof(valor))
    
    for i in range(len (vector2)):# 8n + 2
        valor =  int(input("Ingrese el valor () para el vector 2: ".format(i + 1))) #5(n)
        vector2[i] = valor
    #print(sys.getsizeof(valor))

    # Sumar elementos de los vectores
    for i in range(len (vector3)): #2n +2 ------> 5n + 2
        vector3[i] = suma(vector1[i], vector2[i]) #1+2(n)
    # Imprimir resultado
    print("El resultado de la suma es: ") #1
    for valor in vector3: #2n + 2 -------> 3n +2
        print(valor) #1(n)
def suma (num1, num2):
    return num1 + num2 #2
main()
#La complejidad temporal para este lagortomo seria de: 24n + 15 = O(n) = n
