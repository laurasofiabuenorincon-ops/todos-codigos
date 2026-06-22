class Nodo():
    def __init__(self, dato):
        self.__padre = None
        self.__dato = dato
        self.__izq = None
        self.__der = None

    def getDato(self):
        return self.__dato
    def getPadre(self):
        return self.__padre
    def getIzq(self):
        return self.__izq
    def getDer(self):
        return self.__der
    
    def setDato(self, dato):
        self.__dato = dato
    def setPadre (self, padre):
        self.__padre = padre
    def setIzq(self, izq):
        self.__izq = izq
    def setDer(self, der):
        self.__der = der
