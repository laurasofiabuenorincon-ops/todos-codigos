#Ejercicio 1
def sumar(a, b):
    return a + b    

#Ejercicio 2
def es_par(numero):
    return numero % 2 == 0

#Ejercicio 3
def factorial(n):
    if n < 0:
        raise ValueError("El número debe ser no negativo")
    elif n == 0 or n == 1:
        return 1
    else:
        resultado = 1
        for i in range(2, n + 1):
            resultado *= i
        return resultado

#Ejercicio 4
def ordenar_lista(lista):
    return sorted(lista)

#Ejercicio 5
def es_palindromo(cadena):
    cadena = cadena.lower().replace(" ", "")
    return cadena == cadena[::-1]

#Ejercicio 6
def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        secuencia = [0, 1]
        for i in range(2, n):
            siguiente = secuencia[i - 1] + secuencia[i - 2]
            secuencia.append(siguiente)
        return secuencia

#Ejercicio 7
def potencia(base, exponente):
    if exponente < 0:
        raise ValueError("El exponente debe ser no negativo")
    resultado = 1
    for _ in range(exponente):
        resultado *= base
    return resultado

#Ejercicio 8
#numeros primos
def es_primo(numero):
    if numero <= 1:
        return False
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            return False
    return True

#Ejercicio 9
def buscar_elemento(lista, elemento):
    for i in range(len(lista)):
        if lista[i] == elemento:
            return i
    return -1

