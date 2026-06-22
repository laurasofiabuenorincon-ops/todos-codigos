from lista import ListaEnlazada

lista = ListaEnlazada()
for i in range(1, 21):
    lista.agregar_nodo(i)

print("Lista original:")
lista.imprimir_lista()

lista.eliminar_nodo_posicion(10)

print("Lista después de eliminar el nodo en la posición 11:")
lista.imprimir_lista()

