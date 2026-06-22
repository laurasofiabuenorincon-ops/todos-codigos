class Camion:
    """Clase para representar un camión en la flota."""
    def __init__(self, placa, modelo, marca):
        self.placa = placa
        self.modelo = modelo
        self.marca = marca
        self.carga = []
        self.carga_peso = 0
        self.carga_valor = 0

    def agregar_elemento(self, elemento):
        """Agregar un elemento al camión."""
        self.carga.append(elemento)
        self.carga_peso += elemento.peso
        self.carga_valor += elemento.valor

    def __lt__(self, other):
        """Sobrecargar el operador < para ordenar los camiones por peso de carga de forma ascendente."""
        return self.carga_peso < other.carga_peso  # Orden ascendente por peso de carga