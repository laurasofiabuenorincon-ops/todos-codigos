class vectorEjemplo: 
    
    def __init__(self):               
        self.vector = [None] * 8      # 2 
        # T1 = 2

    def ingresar_datos(self):         # 6n + 4
        for i in range(len(self.vector)):  # 2n + 2 
            dato = int(input(f"Ingrese el dato {i + 1}:"))  # 4n 
            self.vector[i] = dato      # 2n 
        # Total: (2n + 2) + 4n + 2n = 6n + 4
        # T2 = 6n + 4

    def acumulado_total(self):        # 3n + 4
        acumulado = 0                 # 1
        for dato in self.vector:      # 2n + 2
            acumulado += dato         # 1n
        return acumulado              # 1
        # Total: 1 + (2n + 2) + n + 1 = 3n + 4
        # T3 = 3n + 4

    def acumulado_mayores_36(self):   # 5n + 4
        acumulado = 0                 # 1
        for dato in self.vector:      # 2n + 2
            if dato > 36:             # 2n
                acumulado += dato     # 1n
        return acumulado              # 1
        # Total: 1 + (2n + 2) + 2n + n + 1 = 5n + 4
        # T4 = 5n + 4

    def mayores_50(self):             # 5n + 4
        cantidad = 0                  # 1
        for dato in self.vector:      # 2n + 2
            if dato > 50:             # 2n
                cantidad += 1         # 1n
        return cantidad               # 1
        # Total: 1 + (2n + 2) + 2n + n + 1 = 5n + 4
        # T5 = 5n + 4


vectorEjemplo = vectorEjemplo()       # 2
vectorEjemplo.ingresar_datos()        # 6n + 4

print(f"Valor total acumulado de todos los elementos: {vectorEjemplo.acumulado_total()}")  
#  2 + (3n + 4) = 3n + 6

print(f"Valor total acumulado de elementos mayores a 36: {vectorEjemplo.acumulado_mayores_36()}")  
# 2 + (5n + 4) = 5n + 6

print(f"Cantidad de valores mayores a 50: {vectorEjemplo.mayores_50()}")  
# 2+ (5n + 4) = 5n + 6