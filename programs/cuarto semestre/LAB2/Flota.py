
class Flota:
    """Clase para gestionar los camiones en la flota."""
    def __init__(self):
        self.camiones = []

    def agregar_camion(self, camion):
        """Agregar un camión a la flota."""
        self.camiones.append(camion)

    def quick_sort(self, lista):
        """Algoritmo Quick Sort para ordenar los camiones por peso de carga."""
        if len(lista) <= 1:
            return lista
        pivot = lista[len(lista) // 2]
        izquierda = [x for x in lista if x < pivot]
        derecha = [x for x in lista if x > pivot]
        return self.quick_sort(izquierda) + [pivot] + self.quick_sort(derecha)

    def ordenar_camiones(self):
        """Ordenar los camiones por el peso de carga usando Quick Sort."""
        self.camiones = self.quick_sort(self.camiones)

    def obtener_camion_menos_cargado(self):
        """Obtener el camión con menor peso de carga."""
        self.ordenar_camiones()  # Ordena antes de obtener el camión con menor carga
        return self.camiones[0] if self.camiones else None
