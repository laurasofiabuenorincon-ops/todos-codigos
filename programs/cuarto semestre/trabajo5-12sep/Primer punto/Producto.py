class Producto:
    def __init__(self, nombre, categoria, precio_neto, iva):
        self.nombre = nombre #1
        self.categoria = categoria #1
        self.precio_neto = precio_neto #1
        self.iva = iva #1
        self.precio_total = self.calcular_precio_total() #1

    def calcular_precio_total(self):
        return self.precio_neto + (self.precio_neto * self.iva / 100)
