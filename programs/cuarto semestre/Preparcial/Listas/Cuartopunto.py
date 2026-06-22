class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaEnlazada:
    def __init__(self):
        self.cabeza = None

    def recorrer(self):
        puntero = self.cabeza
        elementos = []
        while puntero is not None:
            elementos.append(puntero.dato)
            puntero = puntero.siguiente
        return elementos

    def agregar_final(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo_nodo
        else:
            puntero = self.cabeza
            while puntero.siguiente is not None:
                puntero = puntero.siguiente
            puntero.siguiente = nuevo_nodo

    def eliminar_nodo_despues_de(self, nodo_despues):
        puntero = self.cabeza
        while puntero is not None:
            if puntero.dato == nodo_despues and puntero.siguiente is not None:
                puntero.siguiente = puntero.siguiente.siguiente
                break
            puntero = puntero.siguiente

def main():
    lista = ListaEnlazada()
    for i in range(1, 21):
        lista.agregar_final(i)

    lista_original = lista.recorrer()
    lista.eliminar_nodo_despues_de(9)
    lista_despues = lista.recorrer()

    print("Lista original:", lista_original)
    print("Lista después de eliminar el nodo:", lista_despues)

if __name__ == "__main__":
    main()