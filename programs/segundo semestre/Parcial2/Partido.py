from datetime import datetime

class Partido():
    def _init_(self, identificador, fecha, equipo_local, equipo_visitante, goles_visitante, goles_local, ):
        self.identificador = identificador
        self.fecha = fecha
        self.equipo_local = equipo_local
        self.equipo_visitante = equipo_visitante
        self.goles_visitante = goles_visitante
        self.goles_local = goles_local

    def getIdentificador(self):
        return self.identificador

    def setIdentificador(self, identificador):
        self.identificador = identificador

    def getFecha(self):
        return self.fecha

    def setFecha(self, fecha):
        self.fecha = fecha

    def getEquipo_local(self):
        return self.equipo_local

    def setEquipo_local(self, equipo_local):
        self.equipo_local = equipo_local

    def getEquipo_visitante(self):
        return self.equipo_visitante

    def setEquipo_visitante(self, equipo_visitante):
        self.equipo_visitante = equipo_visitante

    def getGoles_visitante(self):
        return self.goles_visitante

    def setGoles_visitante(self, goles_visitante):
        self.goles_visitante = goles_visitante

    def getGoles_local(self):
        return self.goles_local

    def setGoles_local(self, goles_local):
        self.goles_local = goles_local


