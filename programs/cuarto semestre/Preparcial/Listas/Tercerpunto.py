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

    def eliminar_despues_de_mayor_21(self):
        puntero = self.cabeza
        while puntero is not None:
            if puntero.dato > 21 and puntero.siguiente is not None:
                puntero.siguiente = puntero.siguiente.siguiente
                break
            puntero = puntero.siguiente

def main():
    lista = ListaEnlazada()
    elementos = [i * 4 for i in range(1, 11)]
    for elemento in elementos:
        lista.agregar_inicio(elemento)

    print("Lista original:")
    lista.recorrer()

    lista.eliminar_despues_de_mayor_21()

    print("\nLista después de eliminar el nodo:")
    lista.recorrer()

if __name__ == "__main__":
    main()
