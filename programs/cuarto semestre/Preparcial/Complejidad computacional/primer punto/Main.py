from Empleado import Empleado

def main(): #30
    #Pedir información al usuario
    nombre = input("Digite el nombre del empleado: ") #2
    cedula = input("Digite la cedula del empleado: ") #2
    edad = int(input("Digite la edad del empleado: ")) #3
    salario = int(input("Digite el salario del empleado:: ")) #3

    # Crear un objeto de la clase Empleado
    mi_empleado = Empleado (nombre, cedula, edad, salario) #1+4

    # Calcular las contribuciones
    salud = mi_empleado.salario * 0.125  #2
    pension = mi_empleado.salario * 0.16 #2
    riesgo = mi_empleado.salario * 0.035 #2

    # Mostrar los resultados
    print(f"Deberá pagar por concepto de Salud: {salud}") #2
    print(f"Deberá pagar por concepto de pensión: {pension}") #2
    print(f"Deberá pagar por concepto de Riesgos Profesionales ARL: {riesgo}") #2

#Tn()=30 - complejidad temporal
#O(1) se mantiene constante