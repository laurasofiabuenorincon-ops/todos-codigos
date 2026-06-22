from Nodo import Nodo

class Lista():
    def __init__(self):
        self.__cabeza = None
        self.__cola = None

    def getCabeza(self):
        return self.__cabeza
    def getCola(self):
        return self.__cola

    def setCabeza(self, cabeza):
        self.__cabeza = cabeza
    def setCola(self, cola):
        self.__cola = cola

    def validarListaVacia(self, dato):
        if(self.__cabeza == None and self.__cola == None):
            nuevoNodo = Nodo(dato)
            self.__cabeza = nuevoNodo
            self.__cola = nuevoNodo
            print("Primer dato agregado a la lista con éxito.")
            return True
        return False

    def agregarInicio(self, dato):
        if(self.validarListaVacia(dato)):
            pass
        else:
            nuevoNodo = Nodo(dato)
            nuevoNodo.setSig(self.__cabeza)
            self.__cabeza = nuevoNodo
            print("Dato {} agregado al inicio de la lista con éxito.".format(dato))

    def agregarFinal(self, dato):
        if(self.validarListaVacia(dato)):
            pass
        else:
            nuevoNodo = Nodo(dato)
            self.__cola.setSig(nuevoNodo)
            self.__cola = nuevoNodo
            print("Dato {} agregado al final de la lista con éxito.".format(dato))

    def agregarAntes(self, dato, criterio):
        if(self.validarListaVacia(dato)):
            pass
        elif(self.__cabeza.getDato() == criterio):
            self.agregarInicio(dato)
        else:
            nuevoNodo = Nodo(dato)
            nodoActual = self.__cabeza
            while(nodoActual.getSig().getDato() !=criterio):
                if (nodoActual.getSig() != None):
                    nodoActual = nodoActual.getSig()
                else:
                    break
            nuevoNodo.setSig(nodoActual.getSig())
            nodoActual.setSig(nuevoNodo)
            print("Dato {} agregado a la lista antes de {} con éxito.".format(dato, criterio))

    def agregarDespues(self, dato, criterio):
        if(self.validarListaVacia(dato)):
            pass
        else:
            nuevoNodo = Nodo(dato)
            nodoActual = self.__cabeza
            while(nodoActual.getDato() !=criterio):
                if nodoActual.getSig() !=None:
                    nodoActual = nodoActual.getSig()
                else:
                    break
            nuevoNodo.setSig(nodoActual.getSig())
            nodoActual.setSig(nuevoNodo)
            if nodoActual == self.__cola:
                self.__cola = nuevoNodo
            print("Dato {} agregado a la lista después de {} con éxito.".format(dato, criterio))        

    def eliminarInicio(self):
        if(self.__cabeza != None):
            if(self.__cabeza == self.__cola):
                self.__cabeza = None
                self.__cola = None      
                print("Elemento eliminado con éxito, la lista está vacía.")
            else:
                nodoActual = self.__cabeza
                self.__cabeza = self.__cabeza.getSig()
                nodoActual.setSig(None)
                print("Elemento {} eliminado con éxito al inicio de la lista.".format(nodoActual.getDato()))
        else:
            print("No se puede eliminar el elemento, la lista está vacía.")

    def eliminarFinal(self):
        if(self.__cabeza != None):
            if(self.__cabeza == self.__cola):
                self.__cabeza = None
                self.__cola = None      
                print("Elemento eliminado con éxito, la lista está vacía.")
            else:
                nodoActual = self.__cabeza
                while(nodoActual.getSig() != self.__cola):
                    nodoActual = nodoActual.getSig()
                self.__cola = nodoActual
                print("Elemento {} eliminado con éxito al inicio de la lista.".format(nodoActual.getSig().getDato()))
                nodoActual.setSig(None)
        else:
            print("No se puede eliminar el elemento, la lista está vacía.")

    def eliminarAntes(self, criterio):
        if(self.__cabeza !=None):
           if(self.__cabeza == self.__cola):
               print("No se puede eliminar el elemento debido a que la lista posee solo un dato")
           elif(self.__cabeza.getSig().getDato() == criterio):
               self.eliminarInicio()
           else:
                nodoActual = self.__cabeza
                while(nodoActual.getSig().getSig().getDato() != criterio):
                    if(nodoActual.getSig() !=None):
                        nodoActual = nodoActual.getSig()
                nodoEliminar = nodoActual.getSig()
                nodoActual.setSig(nodoEliminar.getSig())
                nodoEliminar.setSig(None)
                print("Elemento {} eliminado con éxito antes de {}".format(nodoEliminar.getDato(), criterio))
        else:
            print("No se puede eliminar el elemento, la lista está vacía.")
    
    def eliminarDespues(self, criterio):
        if(self.__cabeza !=None):
            if(self.__cabeza == self.__cola):
                print("No se puede eliminar el elemento debido a que la lista posee solo un dato")
            else:
                nodoActual = self.__cabeza
                while(nodoActual.getDato()!= criterio):
                    if(nodoActual.getSig() !=None):
                        nodoActual = nodoActual.getSig()
                nodoEliminar = nodoActual.getSig()
                nodoActual.setSig(nodoEliminar.getSig())
                nodoEliminar.setSig(None)
                print("Elemento {} eliminado con éxito después de {}".format(nodoEliminar.getDato(), criterio))
        else:
            print("No se puede eliminar el elemento, la lista está vacía.")

    def imprimirLista(self):
        if self.__cabeza !=None:
            texto = ""
            nodoActual = self.__cabeza
            while nodoActual !=None:
                texto += str(nodoActual.getDato()) + "->"
                nodoActual = nodoActual.getSig()
            texto += "None"
            print("La lista actual es: "+texto)
        else:
            print("La lista está vaciá")
