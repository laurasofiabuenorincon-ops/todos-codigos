class VectorEjemplo:

    def __init__(self):
        self.vector = [None] * 8  #2

    def ingresar_datos(self): #8n+2
        for i in range(len(self.vector)): #2n+2
            dato = int(input(f"Ingrese el dato {i + 1}: ")) #5n
            self.vector[i] = dato #1n

    def acumulado_total(self):#3n+4
        acumulado = 0 #1
        for dato in self.vector: #2n+2
            acumulado += dato #1n
        return acumulado #1

    def acumulado_mayores_36(self): #3n+6
        acumulado = 0 #1
        for dato in self.vector: #2n+2
            if dato > 36: #2
                acumulado += dato #1n
        return acumulado #1

    def mayores_50(self): #3n+6
        cantidad = 0 #1
        for dato in self.vector: #2n+2
            if dato > 50: #2
                cantidad += 1 #1n
        return cantidad #1

# Crea una instancia de la clase y ejecuta los métodos
vector_ejemplo = VectorEjemplo() #17n+29
vector_ejemplo.ingresar_datos() #8n+2
print(f"Valor total acumulado de todos los elementos: {vector_ejemplo.acumulado_total()}") #3
print(f"Valor total acumulado de elementos mayores a 36: {vector_ejemplo.acumulado_mayores_36()}")#3
print(f"Cantidad de valores mayores a 50: {vector_ejemplo.mayores_50()}") #3

#Tn()= 17n+29
#O(n)
