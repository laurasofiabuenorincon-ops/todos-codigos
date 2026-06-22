from Estudiante import Estudiante


class Main():
    def contar_aprobados_por_sexo(estudiantes, sexo):
        contador = 0
        for e in estudiantes:
            if e.sexo == sexo and e.aprobo():
                contador += 1
        
        return contador


    def obtener_aprobados(estudiantes):
        aprobados = []
        for e in estudiantes:
            if e.aprobo():
                aprobados.append(e.nombre)
        
        return aprobados


    def cargar_estudiantes(cantidad):
        estudiantes = []
        for i in range(cantidad):
            print(f"\nEstudiante {i+1}:")
            nombre = input("Nombre: ")
            edad = int(input("Edad: "))
            sexo = input("Sexo (M/F): ").upper()
            nota = float(input("Nota: "))
            
            estudiante = Estudiante(nombre, edad, sexo, nota)
            estudiantes.append(estudiante)
        return estudiantes

    print("Carga de la primera lista de 8 estudiantes")
    lista1 = cargar_estudiantes(8)

    print("\nCarga de la segunda lista de 8 estudiantes")
    lista2 = cargar_estudiantes(8)

    todos_los_estudiantes = lista1 + lista2

    hombres_aprobados = contar_aprobados_por_sexo(todos_los_estudiantes, 'M')
    mujeres_aprobadas = contar_aprobados_por_sexo(todos_los_estudiantes, 'F')

    nombres_aprobados = obtener_aprobados(todos_los_estudiantes)

    print(f"\nResultados:")
    print(f"Hombres aprobados: {hombres_aprobados}")
    print(f"Mujeres aprobadas: {mujeres_aprobadas}")
    print(f"Estudiantes que recibirán el estímulo académico: {nombres_aprobados}")
