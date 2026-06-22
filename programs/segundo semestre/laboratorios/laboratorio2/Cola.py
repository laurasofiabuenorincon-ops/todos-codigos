from Proceso import Proceso

class Cola(Proceso):
    def remover(self, cantidad):
        if not self.datos:
            print("No hay datos en la cola.")
            return

        if cantidad > len(self.datos):
            cantidad = len(self.datos)

        valores = []
        for _ in range(cantidad):
            valores.append(self.datos.pop(0))  

        print(f"Valores removidos: {valores}")