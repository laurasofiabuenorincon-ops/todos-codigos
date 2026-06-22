def recursive_division(dividend, divisor, quotient=0):#4n+3
    # Caso base: si el dividendo es menor que el divisor, la división ha terminado
    if dividend < divisor: #1
        return quotient#1
    else:
        # Llamada recursiva: restar el divisor al dividendo y aumentar el cociente
        return recursive_division(dividend - divisor, divisor, quotient + 1) #2n        T(9) O(n)
    

resultado = recursive_division(20,4) #4n+1

print(f"El resultado de 20 dividido entre 4 es:{resultado}") #2

'''
2 + T(n-4)
T(20) = 2+T(20-4) = 2 + T(16-4)=12
T(16) = 2+T(16-4) = 2 + T(12-2)=10
T(12) = 2+T(12-4) = 2 + T(8-0)=8
T(8) = 2+T(8-4) = 2 + T(4+2)=6
T(4) = 2+T(4-4) = 2 + T(0+4)=4
T(0) = 2
n=0
n=4
'''