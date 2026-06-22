from votante import Votante

class GestorVotantes:
    def __init__(self):
        self.votantes = [] #1 cada uno cuanta una vez

    def ingresar_votantes(self): #12n+2 en total
        for i in range(18): #2n+2 n=2
            print(f"\nVotante {i+1}:") #3n
            nombre = self.validar_nombre() #1n
            edad = self.validar_edad() #1n
            sexo = self.validar_sexo() #1n
            self.votantes.append(Votante(nombre, edad, sexo)) #4n

    def validar_nombre(self): #6n+1 en total
        while True: #n+1
            nombre = input("Ingrese el nombre: ") #2n
            if nombre.replace(" ", "").isalpha(): #2n
                return nombre #1
            print("Error: El nombre solo debe contener letras y espacios.") #1n

    def validar_edad(self):#8n+1 en total
        while True: #n+1
            edad = input("Ingrese la edad: ") #2n
            if edad.isdigit() and int(edad) > 0: #4n
                return int(edad)
            print("Error: La edad debe ser un número entero positivo.") #1n

    def validar_sexo(self):#7n+1
        while True: #n+1
            sexo = input("Ingrese el sexo (M/F): ").upper() #3n
            if sexo in ['M', 'F']: #2n
                return sexo 
            print("Error: Por favor, ingrese 'M' para masculino o 'F' para femenino.")#1n

    def contar_por_rango_edad(self): #8n+8 en total
        rango_18_20 = 0 #1
        rango_21_30 = 0 #1
        mayores_30 = 0 #1

        for votante in self.votantes: #2n+2
            if 18 <= votante.edad <= 20:#2n
                rango_18_20 += 1 #1
            elif 21 <= votante.edad <= 30: #2n
                rango_21_30 += 1 #1
            elif votante.edad > 30: #1n
                mayores_30 += 1 #1n

        return rango_18_20, rango_21_30, mayores_30 #3

    def mostrar_resultados(self):#8n+18 en total
        rango_18_20, rango_21_30, mayores_30 = self.contar_por_rango_edad() #8n + 8+3
        print("\nResultados:")#1
        print(f"a. Votantes entre 18 y 20 años: {rango_18_20}")#2
        print(f"b. Votantes entre 21 y 30 años: {rango_21_30}")#2
        print(f"c. Votantes mayores de 30 años: {mayores_30}")#2