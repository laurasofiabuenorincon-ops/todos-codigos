class Producto:
    def __init__(self, nombre, categoria, precio_neto, precio_total, iva):
        self.nombre = nombre
        self.categoria = categoria
        self.precio_neto = precio_neto
        self.precio_total = precio_total
        self.iva = iva

def capturar_productos():
    productos = [] #1
    for i in range(12): #2n+2 n=12
        print(f"\nIngrese los detalles del producto {i + 1}:") #3
        nombre = input("Nombre: ") #2
        categoria = input("Categoría (granos/lácteos/verduras/aseo): ").lower() #3
        precio_neto = float(input("Precio neto: ")) #3
        iva = float(input("IVA: ")) #3
        precio_total = precio_neto + iva #1

        producto = Producto(nombre, categoria, precio_neto, precio_total, iva)
        productos.append(producto)
    
    return productos

def calcular_acumulado_precio_total_granos(productos):
    acumulado = sum(p.precio_total for p in productos if p.categoria == 'granos')
    return acumulado

def calcular_acumulado_precio_neto_lacteos(productos):
    acumulado = sum(p.precio_neto for p in productos if p.categoria == 'lácteos' and p.precio_neto > 13000)
    return acumulado

def calcular_promedio_precio_neto_verduras(productos):
    verduras = [p.precio_neto for p in productos if p.categoria == 'verduras']
    if len(verduras) > 0:
        promedio = sum(verduras) / len(verduras)
        return promedio
    else:
        return 0

def calcular_promedio_precio_neto_aseo_menor_20000(productos):
    aseo = [p.precio_neto for p in productos if p.categoria == 'aseo' and p.precio_total < 20000]
    if len(aseo) > 0:
        promedio = sum(aseo) / len(aseo)
        return promedio
    else:
        return 0

def main():
    productos = capturar_productos()

    acumulado_granos = calcular_acumulado_precio_total_granos(productos)
    print(f"\nAcumulado del precio total de productos de la categoría 'granos': {acumulado_granos:.2f}")

    acumulado_lacteos = calcular_acumulado_precio_neto_lacteos(productos)
    print(f"Acumulado del precio neto de productos de la categoría 'lácteos' con precio neto mayor a 13000: {acumulado_lacteos:.2f}")

    promedio_verduras = calcular_promedio_precio_neto_verduras(productos)
    print(f"Promedio del precio neto de productos de la categoría 'verduras': {promedio_verduras:.2f}")

    promedio_aseo = calcular_promedio_precio_neto_aseo_menor_20000(productos)
    print(f"Promedio del precio neto de productos de la categoría 'aseo' con precio total menor a 20000: {promedio_aseo:.2f}")

if __name__ == "__main__":
    main()