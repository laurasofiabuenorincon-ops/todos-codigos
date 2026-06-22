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

def main():
    lista = ListaEnlazada()
    for i in range(1, 11):
        lista.agregar_final(i)

    lista_original = lista.recorrer()
    lista.agregar_final(11)
    lista_despues = lista.recorrer()

    print("Lista original:", lista_original)
    print("Lista después de agregar un nodo al final:", lista_despues)

if __name__ == "__main__":
    main()
