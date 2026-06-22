from Nodo import Nodo

class ListaEnlazada:
    def __init__(self):
        self.primero = None

    def agregar_nodo(self, valor):
        nuevo_nodo = Nodo(valor)
        if not self.primero:
            self.primero = nuevo_nodo
        else:
            actual = self.primero
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo

    def eliminar_nodo_posicion(self, posicion):
        if self.primero is None:
            return
        actual = self.primero
        if posicion == 0:
            self.primero = actual.siguiente
            actual = None
            return
        for i in range(posicion - 1):
            actual = actual.siguiente
            if actual is None:
                return
        nodo_a_eliminar = actual.siguiente
        if nodo_a_eliminar is None:
            return
        actual.siguiente = nodo_a_eliminar.siguiente
        nodo_a_eliminar = None

    def imprimir_lista(self):
        actual = self.primero
        while actual:
            print(actual.valor, end=" -> ")
            actual = actual.siguiente
        print("None")