import sys

class Persona:
    def __init__(self, edad):
        self.edad = edad #----------->      (1) Unidad temporal
        print("Tamaño de atributo edad en Persona:", sys.getsizeof(self.edad))