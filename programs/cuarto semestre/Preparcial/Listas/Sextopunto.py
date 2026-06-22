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

    def eliminar_nodo_antes_de(self, valor):
        puntero = self.cabeza
        anterior = None
        nodo_anterior = None
        
        while puntero is not None:
            if puntero.dato > valor:
                if nodo_anterior is not None:
                    nodo_anterior.siguiente = puntero
                else:
                    self.cabeza = puntero
                return
            nodo_anterior = anterior
            anterior = puntero
            puntero = puntero.siguiente

        if nodo_anterior is not None:  # Si hay un nodo antes de puntero
            nodo_anterior.siguiente = puntero

def main():
    lista = ListaEnlazada()
    for i in range(1, 11):
        lista.agregar_final(i * 5)

    lista_original = lista.recorrer()
    lista.eliminar_nodo_antes_de(37)
    lista_despues = lista.recorrer()

    print("Lista original:", lista_original)
    print("Lista después de eliminar un nodo antes del primer elemento mayor a 37:", lista_despues)

if __name__ == "__main__":
    main()
