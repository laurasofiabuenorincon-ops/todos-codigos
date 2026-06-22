from typing import List, Optional
from models.estudiante import Estudiante

# Base de datos en memoria y contador (gestión interna del servicio)
estudiantes_db: List[Estudiante] = []
contador_id: int = 1


def listar_estudiantes() -> List[Estudiante]:
    return estudiantes_db


def crear_estudiante(est: Estudiante) -> Estudiante:
    global contador_id
    data = est.dict()
    data["id"] = contador_id
    nuevo = Estudiante(**data)
    estudiantes_db.append(nuevo)
    contador_id += 1
    return nuevo


def obtener_estudiante(id: int) -> Optional[Estudiante]:
    for e in estudiantes_db:
        if e.id == id:
            return e
    return None


def actualizar_estudiante(id: int, est: Estudiante) -> Optional[Estudiante]:
    for i, e in enumerate(estudiantes_db):
        if e.id == id:
            data = est.dict()
            data["id"] = id
            actualizado = Estudiante(**data)
            estudiantes_db[i] = actualizado
            return actualizado
    return None


def eliminar_estudiante(id: int) -> bool:
    for i, e in enumerate(estudiantes_db):
        if e.id == id:
            estudiantes_db.pop(i)
            return True
    return False


def buscar_por_semestre(semestre: str) -> List[Estudiante]:
    return [e for e in estudiantes_db if e.semestre == semestre]
