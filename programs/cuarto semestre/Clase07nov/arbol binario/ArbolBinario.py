from Nodo import Nodo

class ArbolBinario():
    def __init__(self):
        self.__raiz = None
    
    def getRaiz(self):
        return self.__raiz
    def setRaiz(self, raiz):
        self.__raiz = raiz
    
    def insertarNodo(self, dato, raiz):
        if (raiz == None):
            nodo = Nodo(dato)
            self.setRaiz(nodo)
            print("El nodo {} a sido insertado al árbol".format(nodo.getDato()))
            return 
        else:
            if(raiz.getDato() >= dato):
                #izq
                if(raiz.getIzq() == None):
                    nodo = Nodo(dato)
                    raiz.setIzq(nodo)
                    print("El nodo {} a sido insertado al árbol".format(nodo.getDato()))
                else:
                    self.insertarNodo(dato, raiz.getIzq())
            else:
                #der
                if(raiz.getDer() == None):
                    nodo = Nodo(dato)
                    raiz.setDer(nodo)
                    print("El nodo {} a sido insertado al árbol".format(nodo.getDato()))
                    return
                else:
                    self.insertarNodo(dato, raiz.getDer())

    def recorrerInOrden(self, raiz):
        if(raiz != None):
            self.recorrerInOrden(raiz.getIzq())
            print(str(raiz.getDato())+" -> ")
            self.recorrerInOrden(raiz.getDer())
        else:
            return
        
    def recorrerPreOrden(self, raiz):
        if(raiz != None):
            print(str(raiz.getDato())+ " -> ")
            self.recorrerPreOrden(raiz.getIzq())
            self.recorrerPreOrden(raiz.getDer())
        else:
            return
        
    def recorerPostOrden(self, raiz):
        if(raiz != None):
            self.recorerPostOrden(raiz.getIzq())
            self.recorerPostOrden(raiz.getDer())
            print(str(raiz.getDato())+ " -> ")
        else:
            return
    
    def buscarNodo(self, dato, raiz):
        nodoBuscar = None
        if(raiz != None):
            if(raiz.getDato() == dato):
                print("El dato {} se a encontrado en el árbol".format(dato))
                nodoBuscar = raiz
                return nodoBuscar
            else:
                if(raiz.getDato() >= dato):
                    #izq
                    self.buscarNodo(dato, raiz.getIzq())
                else:
                    #der
                    self.buscarNodo(dato, raiz.getDer())
        else:
            print("El dato {} no se encontró en el árbol".format(dato))
            return nodoBuscar
    
    def eliminarNodo(self, dato, raiz):
        nodoEliminar = self.buscarNodo(dato, raiz)
        if(self.buscarNodo(dato, raiz) != None):
            if(nodoEliminar.getIzq() == None and nodoEliminar.getDer == None):
                #eliminar hoja
                if(nodoEliminar.getPadre().getDato() >= nodoEliminar.getDato()):
                    #izq
                    nodoEliminar.getPadre().setIzq(None)
                    print("El dato {} se elimino del arbol".format(nodoEliminar.getDato()))
                else:
                    #der
                    nodoEliminar.getPadre().setDer(None)
            else:
                #eliminarRama
                pass