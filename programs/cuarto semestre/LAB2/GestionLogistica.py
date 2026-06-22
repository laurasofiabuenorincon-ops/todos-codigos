class GestionLogistica:
    """Clase para manejar la logística entre la bodega y la flota."""
    def __init__(self, bodega, flota):
        self.bodega = bodega
        self.flota = flota

    def distribuir_carga(self):
        """Distribuir elementos de la bodega a los camiones de forma equilibrada."""
        if not self.flota.camiones:
            return

        # Calcular peso objetivo por camión
        peso_total = self.bodega.peso_total()
        peso_objetivo = peso_total / len(self.flota.camiones)
        
        # Ordenar elementos por peso usando Quick Sort
        self.bodega.ordenar_elementos()

        # Distribuir elementos
        elementos_no_asignados = []
        for elemento in self.bodega.elementos[:]:
            camion = self.flota.obtener_camion_menos_cargado()
            if camion.carga_peso + elemento.peso <= peso_objetivo * 1.1:  # 10% de tolerancia
                camion.agregar_elemento(elemento)
                self.bodega.elementos.remove(elemento)
            else:
                elementos_no_asignados.append(elemento)

        # Intentar distribuir elementos no asignados
        for elemento in elementos_no_asignados:
            camion = self.flota.obtener_camion_menos_cargado()
            if camion.carga_peso + elemento.peso <= peso_objetivo * 1.3:  # 30% de tolerancia
                camion.agregar_elemento(elemento)
                self.bodega.elementos.remove(elemento)

    def mostrar_solucion(self):
        """Mostrar los resultados de la distribución."""
        print("\n=== SOLUCIÓN DE DISTRIBUCIÓN ===")
        for camion in self.flota.camiones:
            print(f"\nCamión {camion.placa}:")
            print(f"Modelo: {camion.modelo}, Marca: {camion.marca}")
            print(f"Carga total: {camion.carga_peso:.2f} kg")
            print(f"Valor total: ${camion.carga_valor:.2f}")
            print("Elementos transportados:")
            for elemento in camion.carga:
                print(f"- {elemento.nombre} (Código: {elemento.codigo}, "
                      f"Peso: {elemento.peso:.2f} kg, Valor: ${elemento.valor:.2f})")

        print("\nElementos restantes en bodega:")
        if not self.bodega.elementos:
            print("No hay elementos restantes")
        else:
            for elemento in self.bodega.elementos:
                print(f"- {elemento.nombre} (Código: {elemento.codigo}, "
                      f"Peso: {elemento.peso:.2f} kg, Valor: ${elemento.valor:.2f})")
