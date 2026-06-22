from Division import recursive_division

def main():#11
    print("=== Algoritmo Recursivo: División de Números Enteros ===") #1
    
    # Ingresar los valores de dividendo y divisor
    dividend = int(input("Ingrese el dividendo (número a dividir): ")) #2
    divisor = int(input("Ingrese el divisor (número por el cual se divide): "))#2
    
    # Verificar que el divisor no sea cero
    if divisor == 0: #1
        print("Error: No se puede dividir entre cero.") #1
        return 
    
    # Llamada a la función recursiva
    quotient = recursive_division(dividend, divisor) #4n+3
    
    # Mostrar el resultado
    print(f"El resultado de la división recursiva de {dividend} entre {divisor} es: {quotient}")#2
    
#Alison Chamorro Jimenez
#Laura Sofia Bueno

main()
