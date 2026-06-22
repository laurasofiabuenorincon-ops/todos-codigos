class Estudiante:
    def __init__(self, nombre, edad, sexo, nota): #4
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo
        self.nota = nota


def cargar_estudiantes(): #22n+4
    lista_estudiantes = [] #1 
    for i in range(8): #2n+2
        print(f"\nIngresar datos del estudiante {i+1}:") #1
        nombre = input("Nombre: ") #2
        edad = int(input("Edad: ")) #3
        sexo = input("Sexo (M/F): ").upper() #3
        nota = float(input("Nota: ")) #3
        estudiante = Estudiante(nombre, edad, sexo, nota) #1+4
        lista_estudiantes.append(estudiante)# 1 
    return lista_estudiantes

def contar_aprobados(lista): #6n+6
    hombres_aprobados = 0 #1
    mujeres_aprobadas = 0 #1
    lista_estimulo = [] #1

    for estudiante in lista: #2n +2
        if estudiante.nota >= 4.5: #1
            lista_estimulo.append(estudiante.nombre) #1n
            if estudiante.sexo == 'M': #1n
                hombres_aprobados += 1 #1n
            elif estudiante.sexo == 'F': #1n
                mujeres_aprobadas += 1 #1n
    
    return hombres_aprobados, mujeres_aprobadas, lista_estimulo #1

print("Datos de la primera lista de estudiantes:") #1
lista1 = cargar_estudiantes() #22n + 4+1
print("\nDatos de la segunda lista de estudiantes:")#1
lista2 = cargar_estudiantes() #22n + 4+1 

lista_total = lista1 + lista2 #2

hombres_aprobados, mujeres_aprobadas, lista_estimulo = contar_aprobados(lista_total) #6n + 6+3

print(f"\nHombres aprobados para estímulo: {hombres_aprobados}") #2
print(f"Mujeres aprobadas para estímulo: {mujeres_aprobadas}") #2
print("\nLista de estudiantes que reciben estímulo académico:") #1
for nombre in lista_estimulo: #2n +2 = 3n+2
    print(nombre) #1
    
    #f(n)=53n+30
    #O(g(n)) = O(n)