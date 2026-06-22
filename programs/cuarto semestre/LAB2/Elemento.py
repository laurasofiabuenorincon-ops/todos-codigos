import heapq

class Elemento:
    """Clase para representar un elemento en la bodega."""
    def __init__(self, codigo, nombre, peso, valor):
        self.codigo = codigo
        self.nombre = nombre
        self.peso = peso
        self.valor = valor

    def __lt__(self, other):
        """Sobrecargar el operador < para ordenar por peso de forma descendente."""
        return self.peso > other.peso  # Invertir para orden descendente

