import random
from Persona import Persona
import sys


class ColaSubsidios:
    def __init__(self):
        self.cola = []  #----------------------> 1
        self.total_personas = 0 #----------------------> 1
        self.total_dinero_entregado = 0 #----------------------> 1
        print("Tamaño de cola (lista vacía):", sys.getsizeof(self.cola))
        print("Tamaño de total_personas:", sys.getsizeof(self.total_personas))
        print("Tamaño de total_dinero_entregado:", sys.getsizeof(self.total_dinero_entregado))

    def agregar_persona(self, persona):
        self.cola.append(persona) #----------------------> 1
        self.total_personas += 1 #----------------------> 1
        #print("Tamaño de cola tras agregar persona:", sys.getsizeof(self.cola))

    def generar_beneficiarios(self, cantidad=50):#---------------------->1 --------------> 11n + 7
        '''Genera una lista de personas con edades aleatorias entre 5 y 17 años'''
        for _ in range(cantidad):#  #---------------------->2n + 2 y se repite n veces
            edad = random.randint(5, 17)#---------------------->1(n)
            persona = Persona(edad)     #---------------------->2(n)
            print("Tamaño de Persona:", sys.getsizeof(persona))
            self.agregar_persona(persona)#----------------------> 2(n)
        print("Tamaño total de cola después de generar beneficiarios:", sys.getsizeof(self.cola))
        print("Lista inicial de beneficiarios generada.")#----------------------> 1
        self.mostrar_lista()#-----------> 4n + 2

    def mostrar_lista(self):#----------------------> 4n + 2 
        # Muestra la lista inicial de beneficiarios con sus edades
        for i, persona in enumerate(self.cola, start=1):#----------------------> 2n + 2
            print(f"Beneficiario {i}: Edad = {persona.edad}")#----------------------> 2(n)

    def calcular_monto(self, edad):#-----------------> 11
        # Calcula el monto del subsidio según la edad de la persona
        if 5 <= edad <= 9: #----------------------> 2
            return 60000 #----------------------> 1  
        elif 10 <= edad <= 13: #----------------------> 2
            return 80000 #----------------------> 1
        elif 14 <= edad <= 17:#----------------------> 2
            return 100000 #----------------------> 1
        return 0 #----------------------> 2

    def procesar_reclamo(self):#17n + 18
        # Simula el proceso de reclamo para cada persona en la cola
        while self.cola:# 1  se repite n+1 veces
            persona = self.cola.pop(0)  # Elimina a la primera persona en la cola (FIFO)--------------------> 2(n+1) =2n+2
            monto = self.calcular_monto(persona.edad) #-------------------> 1 + 11 = 12(n+1)= 12n + 12
            self.total_dinero_entregado += monto   #------------------------------>  1(n+1) = n+1
            print(f"Persona con edad {persona.edad} reclamó {monto} pesos.") #-----------------> 2(n+1) = 2n+2

    def mostrar_resumen(self):
        # Muestra la cantidad de personas que reclamaron y el total de dinero entregado
        print(f"Cantidad total de personas que reclamaron el subsidio: {self.total_personas}")#----------------------> 2
        print(f"Total de dinero entregado: {self.total_dinero_entregado} pesos")#----------------------> 2
        print("Tamaño de total_dinero_entregado:", sys.getsizeof(self.total_dinero_entregado))

    def mostrar_cola_final(self):#4n+4
        # Muestra el estado final de la cola
        # print("Tamaño final de la cola:", sys.getsizeof(self.cola))
        if self.cola:
            print("Personas que no reclamaron su subsidio:")#----------------------> 1
            self.mostrar_lista()#----------------------> 4n + 2
        else:
            print("Todos los beneficiarios reclamaron su subsidio, la cola está vacía.") #----------------> 1