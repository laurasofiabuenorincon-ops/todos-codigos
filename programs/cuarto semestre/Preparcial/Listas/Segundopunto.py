class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaEnlazada:
    def __init__(self):
        self.cabeza = None

    def recorrer(self):
        puntero = self.cabeza
        while puntero is not None:
            print(puntero.dato, end=" -> ")
            puntero = puntero.siguiente
        print("None")

    def agregar_inicio(self, dato):
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.siguiente = self.cabeza
        self.cabeza = nuevo_nodo

    def eliminar_inicio(self):
        if self.cabeza is not None:
            self.cabeza = self.cabeza.siguiente

def main():
    lista = ListaEnlazada()
    elementos = [i for i in range(1, 17)]
    for elemento in elementos:
        lista.agregar_inicio(elemento)

    print("Lista original:")
    lista.recorrer()

    lista.eliminar_inicio()

    print("\nLista después de eliminar el nodo al inicio:")
    lista.recorrer()

if __name__ == "__main__":
    main()
