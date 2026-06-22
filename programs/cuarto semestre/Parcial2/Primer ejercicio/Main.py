from ferry import ferry_loading

def main():
    print("=== Algoritmo Voraz: Carga de un Ferry ===")
    
    
    max_time = int(input("Ingrese el tiempo máximo para cargar el ferry (en minutos): "))
    max_weight = int(input("Ingrese el peso máximo soportado por el ferry (en kg): "))
    max_cars = int(input("Ingrese el número máximo de autos que puede transportar el ferry: "))
    
    
    cars = []
    for _ in range(max_cars):
        
        plate = input("Matrícula del auto: ")
        weight = int(input("Peso del auto (en kg): "))
        time = int(input("Tiempo de acceso al ferry (en minutos): "))
        
        cars.append({"plate": plate, "weight": weight, "time": time,"max_cars": max_cars})
        
    
    selected_cars, total_weight = ferry_loading(max_time, max_weight, max_cars, cars)
    
    # Mostrar resultados
    print("\n=== Resultado ===")
    if selected_cars:
        print("Autos seleccionados:")
        for car in selected_cars:
            print(f"Matrícula: {car['plate']}, Peso: {car['weight']} kg, Tiempo: {car['time']} min")
        print(f"Peso total de la carga: {total_weight} kg")
    else:
        print("No fue posible seleccionar ningún auto debido a las restricciones.")
    
#Alison Chamorro Jimenez
#Laura Sofia Bueno
main()