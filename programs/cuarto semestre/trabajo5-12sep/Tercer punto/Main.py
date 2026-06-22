from Votante import Votante

class Main():
    def contar_votantes_rango_edad(votantes, edad_min, edad_max=None):
        if edad_max:
            return len([v for v in votantes if edad_min <= v.edad <= edad_max])
        else:
            return len([v for v in votantes if v.edad > edad_min])


    def cargar_votantes(cantidad):
        votantes = []
        for i in range(cantidad):
            print(f"\nVotante {i+1}:")
            nombre = input("Nombre: ")
            edad = int(input("Edad: "))
            sexo = input("Sexo (M/F): ").upper()

            votante = Votante(nombre, edad, sexo)
            votantes.append(votante)
        return votantes


    print("Carga de votantes")
    votantes = cargar_votantes(18)

    votantes_18_20 = contar_votantes_rango_edad(votantes, 18, 20)
    votantes_21_30 = contar_votantes_rango_edad(votantes, 21, 30)
    votantes_mas_30 = contar_votantes_rango_edad(votantes, 30)

    print(f"\nResultados:")
    print(f"Votantes con edad entre 18 y 20 años: {votantes_18_20}")
    print(f"Votantes con edad entre 21 y 30 años: {votantes_21_30}")
    print(f"Votantes con edad mayor a 30 años: {votantes_mas_30}")
