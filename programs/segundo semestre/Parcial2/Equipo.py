
class Equipo():
    def __init__(self, nombre, numero, entrenador):
        super().__init__(nombre, numero, entrenador)
        self.nombre = nombre
        self.numero = numero
        self.entrenador = entrenador

    def getNombre(self):
        return self.nombre
    
    def getNumero(self):
        return self.numero
    
    def getEntrenador(self):
        return self.entrenador
    
    def setNombre(self, nombre):
        self.nombre = nombre

    def setNumero(self, numero):
        self.numero = numero

    def setEntrenador(self, entrenador):
        self.entrenador = entrenador

    def Crear_equipo_Liga(self, Equipolista):
        nombre = input("Ingrese el nombre del equipo: ", nombre)
        numero = input("Ingrese el numero identificador del equipo: ", numero)
        entrenador = input("Ingrese el nombre del entrenador: ", entrenador)
        equipo = Equipo(nombre, numero, entrenador)
        Equipolista.append(equipo)
        print("Equipo creado con éxito!")

    def Consultar_Equipo_gana(self, Equipolista):
        nombre = input("Ingrese el nombre del equipo: ", nombre)
        numero = input("Ingrese el numero identificador del equipo: ", numero)
        entrenador = input("Ingrese el nombre del entrenador: ", entrenador)
        equipo = Equipo(nombre, numero, entrenador)
        Equipolista.append(equipo)
        print("El equipo {} contra {}: ha ganado {}, con puntaje {}")

    def Consultar_visi_gana(self, Equipolista):
        nombre = input("Ingrese el nombre del equipo: ", nombre)
        numero = input("Ingrese el numero identificador del equipo: ", numero)
        entrenador = input("Ingrese el nombre del entrenador: ", entrenador)
        equipo = Equipo(nombre, numero, entrenador)
        Equipolista.append(equipo)
        print("El equipo visitante ganador es {}")

    def Consultar_Equipo_empata(self, Equipolista):
        nombre = input("Ingrese el nombre del equipo: ", nombre)
        numero = input("Ingrese el numero identificador del equipo: ", numero)
        entrenador = input("Ingrese el nombre del entrenador: ", entrenador)
        equipo = Equipo(nombre, numero, entrenador)
        Equipolista.append(equipo)
        print("Los equipos {} contra {} han quedado empatados con {}")


