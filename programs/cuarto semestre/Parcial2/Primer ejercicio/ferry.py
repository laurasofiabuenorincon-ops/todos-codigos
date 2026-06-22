def ferry_loading(max_time, max_weight, max_cars, cars):
    # Ordenar autos por menor peso (primera prioridad) y menor tiempo de acceso (segunda prioridad)
    cars = sorted(cars, key=lambda car: (car['weight'], car['time']))
    
    selected_cars = []  # Lista de autos seleccionados
    total_weight = 0    # Peso total de la carga
    total_time = 0      # Tiempo total utilizado
    
    for car in cars:
        # Revisar si el auto puede ser agregado sin violar las restricciones
        if (len(selected_cars) < max_cars and
            total_weight + car['weight'] <= max_weight and
            total_time + car['time'] <= max_time):
            
            selected_cars.append(car)
            total_weight += car['weight']
            total_time += car['time']
    
    # Resultados
    return selected_cars, total_weight
