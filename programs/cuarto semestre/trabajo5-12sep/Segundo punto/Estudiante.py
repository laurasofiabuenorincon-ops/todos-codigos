class Estudiante:
    def __init__(self, nombre, edad, sexo, nota):
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo  
        self.nota = nota

    def aprobo(self):
        return self.nota >= 4.5
