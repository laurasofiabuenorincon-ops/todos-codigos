import heapq

class Bodega:
    """Clase para gestionar los elementos en la bodega."""
    def __init__(self):
        self.elementos = []

    def agregar_elemento(self, elemento):
        """Agregar un elemento a la bodega."""
        self.elementos.append(elemento)

    def heap_sort(self):
        """Algoritmo de Heap Sort para ordenar los elementos por peso descendente."""
        heapq.heapify(self.elementos)  # Transformar la lista en un heap
        self.elementos = [heapq.heappop(self.elementos) for _ in range(len(self.elementos))]  # Extraer el heap ordenado

    def ordenar_elementos(self):
        """Ordenar elementos por peso descendente usando Heap Sort."""
        self.heap_sort()

    def peso_total(self):
        """Calcular el peso total de los elementos en bodega."""
        return sum(elemento.peso for elemento in self.elementos)
