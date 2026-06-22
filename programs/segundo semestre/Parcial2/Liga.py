from Equipo import Equipo

class Liga(Equipo):
    Liga = Liga()
    def _init_(self):
        self.equipos = []
        self.partidos = []
        
        def Consultar_Equipo_gana(Equipolista):
            resultado = []
            for partidos in Equipolista:
                if partidos.goles_local > partidos.goles_visitante:
                    print("el equipo ganador es:{} con total de goles de: {}")
        
        def Consultar_visi_gana(Equipolista):
            resultado = []
            for partidos in Equipolista:
                if partidos.goles_local < partidos.goles_visitante:
                    print("el equipo ganador es:{} con total de goles de: {}")
                    
        def Consultar_Equipo_empata(Equipolista):
            resultado = []
            for partidos in Equipolista:
                if partidos.goles_local == partidos.goles_visitante:
                    print("los equipos empatados son: {} con total de goles de: {}")