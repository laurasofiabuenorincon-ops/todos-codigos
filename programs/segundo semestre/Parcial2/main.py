from Equipo import Equipo


class main():
    def main():
        opcion = 999
        Equipolista = []
        while(opcion !=0):
          opcion = int(input("MENU PRINCIPAL\n1. Agregar Partido a la Liga\n2. Consultar Partido ganador\n3. Consultar Visitante ganador\n4. Consultar partido empatado\n0. Salir\n->"))
          if(opcion == 1):
              Equipo.Crear_equipo_Liga(Equipolista)
          elif(opcion == 2):
              Equipo.Consultar_Equipo_gana(Equipolista)
          elif(opcion == 3):
              Equipo.Consultar_visi_gana(Equipolista)
          elif(opcion == 4):
              Equipo.Consultar_Equipo_empata(Equipolista)
          elif(opcion == 0):
              print("Chauu")
          else:
              print("Opcion no valida. Intente de nuevo")
    

           
    main()