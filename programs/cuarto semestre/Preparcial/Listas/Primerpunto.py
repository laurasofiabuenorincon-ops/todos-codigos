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

def main():
    lista = ListaEnlazada()
    elementos = [10, 20, 30, 40, 50, 60]
    for elemento in elementos:
        lista.agregar_inicio(elemento)

    print("Lista original:")
    lista.recorrer()

    nuevo_dato = int(input("\nIngrese el dato para agregar al inicio de la lista: "))
    lista.agregar_inicio(nuevo_dato)

    print("\nLista después de agregar el nuevo nodo al inicio:")
    lista.recorrer()

if __name__ == "__main__":
    main()
