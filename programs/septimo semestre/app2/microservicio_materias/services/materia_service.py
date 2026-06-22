from typing import Any, List, Optional
from pydantic import ValidationError
from models.materia import Materia
from config import MICRO1_URL
import requests

_materias: List[Materia] = []
_next_id = 1

def test():
    respuesta = requests.get(MICRO1_URL)
    resultado = respuesta.json()
    resultado["mensaje"] = resultado["mensaje"] + " - mensaje modificado por micro2"
    return resultado

def list_all() -> List[Materia]:
    return list(_materias)


def get_by_id(materia_id: int) -> Optional[Materia]:
    for m in _materias:
        if m.id == materia_id:
            return m
    return None


def create(materia_data: dict[str, Any]) -> Optional[Materia]:
    global _next_id
    try:
        materia = Materia(**materia_data)
    except ValidationError:
        return None

    if any(m.codigo == materia.codigo for m in _materias):
        return None

    md = materia.model_dump()
    md["id"] = _next_id
    _next_id += 1
    m = Materia(**md)
    _materias.append(m)
    return m


def update(materia_id: int, materia_data: dict[str, Any]) -> Optional[Materia] | bool:
    try:
        materia = Materia(**materia_data)
    except ValidationError:
        return None

    for idx, m in enumerate(_materias):
        if m.id == materia_id:
            codigo_repetido = any(
                other.codigo == materia.codigo and other.id != materia_id for other in _materias
            )
            if codigo_repetido:
                return False

            updated = materia.model_dump()
            updated["id"] = materia_id
            _materias[idx] = Materia(**updated)
            return _materias[idx]
    return None


def delete(materia_id: int) -> bool:
    for idx, m in enumerate(_materias):
        if m.id == materia_id:
            del _materias[idx]
            return True
    return False


def find_by_semestre(semestre: int) -> List[Materia]:
    return [m for m in _materias if m.semestre == semestre]


def list_activas() -> List[Materia]:
    return [m for m in _materias if m.activa]


def estadisticas() -> dict:
    total = len(_materias)
    total_activas = sum(1 for m in _materias if m.activa)
    total_inactivas = total - total_activas
    promedio_creditos = (sum(m.creditos for m in _materias) / total) if total else 0
    return {
        "total": total,
        "activas": total_activas,
        "inactivas": total_inactivas,
        "promedio_creditos": promedio_creditos,
    }
