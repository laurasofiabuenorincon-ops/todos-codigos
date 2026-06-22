from Producto import Producto


class Main():

    def acumulado_precio_total_granos(productos):
        acumulado = {} #1
        for p in productos: #2n+2
            if p.categoria == "Granos": #1n
                acumulado += p.precio_total #1n

    def acumulado_precio_neto_lacteos(productos):
        acumulado = {} #1
        for p in productos: #2n+2
            if p.cateforia == "Lacteos": #1n
                acumulado += p.precio_neto #1n

    def promedio_precio_neto_verduras(productos):
        total_precio = 0 #1
        contador = 0 #1
        for p in productos: #2n+2
            if p.categoria == "Verduras": #1n
                total_precio += p.precio_neto #1n
                contador += 1 #1n
        
        if contador > 0:
            return total_precio / contador
        else:
            return 0

    def promedio_precio_total_aseo(productos):
        total_precio = 0 #1
        contador = 0 #1
        for p in productos:
            if p.categoria == "Aseo" and p.precio_total < 20000:
                total_precio += p.precio_total
                contador += 1
        
        if contador > 0:
            return total_precio / contador
        else:
            return 0


    productos = [] #1
    for i in range(12): #2n+2
        print(f"\nProducto {i+1}") #3n
        nombre = input("Nombre: ") #2n
        categoria = input("Categoría (Granos, Lácteos, Verduras, Aseo): ") #2n
        precio_neto = float(input("Precio Neto: ")) #3n
        iva = float(input("IVA (%): ")) #3n

        producto = Producto(nombre, categoria, precio_neto, iva) #6n (5 del metodo constructor y 1 de la asignacion)
        productos.append(producto) #1n

    acumulado_granos = acumulado_precio_total_granos(productos) #4n+ 4+1
    acumulado_lacteos = acumulado_precio_neto_lacteos(productos) #6n+4+1
    promedio_verduras = promedio_precio_neto_verduras(productos)#6n+10+1
    promedio_aseo = promedio_precio_total_aseo(productos)#6n+10+1

    print("\nResultados:")
    print(f"Acumulado del precio total de los productos de categoría Granos: {acumulado_granos}")#3
    print(f"Acumulado del precio neto de los productos de categoría Lácteos con precio neto > 13000: {acumulado_lacteos}") #3
    print(f"Promedio del precio neto de los productos de categoría Verduras: {promedio_verduras}")#3
    print(f"Promedio del precio total de los productos de categoría Aseo con precio total < 20000: {promedio_aseo}")#3
    
    
    #el resultado es f(n) = 45n+50 -> g(n)= 45n+50
    #O(g(n)) -> O(n)