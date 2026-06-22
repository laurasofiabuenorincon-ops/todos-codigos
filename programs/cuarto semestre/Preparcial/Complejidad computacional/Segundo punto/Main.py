def main():
    vector1 = [None] * 4 #2
    vector2 = [None] * 4 #2
    vector3 = [None] * 4 #2

    # Leer valores del usuario
    for i in range(len(vector1)): #2n+2 = 8n+2
        valor = int(input("Ingrese el valor {} para el vector 1: ".format(i + 1))) #5n
        vector1[i] = valor #1n
    
    for i in range(len(vector2)): #2n+2 = 8n+2
        valor = int(input("Ingrese el valor {} para el vector 2: ".format(i + 1))) #5n
        vector2[i] = valor #1n
    
    # Sumar elementos de los vectores
    for i in range(len(vector3)): #2n+2 = 5n+2
        vector3[i] = suma(vector1[i], vector2[i]) #3n 
        #(la suma vale 2 por el def de abajo y el igual vale 1)

    # Imprimir resultado
    print("El resultado de la suma es: ") #1
    for valor in vector3: #2n+2 =3n+2
        print(valor) #1n

#Tn()= 24n+15 complejidad temporal
def suma(num1, num2):
    return num1 + num2 #2

#O(n) complejidad espacial
