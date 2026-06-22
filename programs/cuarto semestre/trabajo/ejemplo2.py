# Definición de las estructuras de datos
categorias = ["Electrónicos", "Ropa", "Hogar"] #1

subcategorias = {
    "Electrónicos": ["Celulares", "Laptops"],
    "Ropa": ["Camisetas", "Pantalones"],
    "Hogar": ["Cocina", "Decoración"]
} #1

productos = {
    "Celulares": ["iPhone 15", "Samsung S24"],
    "Laptops": ["MacBook", "Dell XPS"],
    "Camisetas": ["Camiseta roja", "Camiseta negra"],
    "Pantalones": ["Vaquero", "Chino"],
    "Cocina": ["Licuadora", "Olla arrocera"],
    "Decoración": ["Cuadro moderno", "Lámpara LED"]
} #1

# Contador para llevar el total de combinaciones
total_combinaciones = 0 #1

for categoria in categorias: #2n+2 = 5n+2
    # Verificamos que la categoría exista en el diccionario de subcategorías
    if categoria not in subcategorias:#2n
        continue #1n 
#Tn()=5n+2

    for subcategoria in subcategorias[categoria]: #2n + 2 = 2n^2+2n
        # Verificamos que la subcategoría tenga productos asociados
        if subcategoria not in productos:#2n
            continue #1n
    #Tn()=5n^2+2n+2

        for producto in productos[subcategoria]:#2n+2 = 2n^2+2n
            # Imprimir la jerarquía completa
            print(f"{categoria} > {subcategoria} > {producto}") #2n
            total_combinaciones += 1 #1n
    #Tn()= 5n^2+2n+2

# Mostrar el total de combinaciones generadas
print(f"\nTotal de combinaciones generadas: {total_combinaciones}") #2

#Tn()= 15n^2+11n+14