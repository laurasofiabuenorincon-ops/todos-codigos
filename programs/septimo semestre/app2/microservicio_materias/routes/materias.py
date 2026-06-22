from fastapi import APIRouter, HTTPException, status
from typing import Any
from microservicio_materias import services
from services.materia_service import (
    list_all,
    get_by_id,
    create,
    update,
    delete,
    find_by_semestre,
    list_activas,
    estadisticas,
)
from fastapi import FastAPI
from services import service

app = FastAPI()

@app.get("/test")
def home():
    return service.test()


router = APIRouter(prefix="/materias", tags=["materias"])


@router.get("")
def api_list_all():
    return list_all()


@router.get("/{materia_id}")
def api_get_by_id(materia_id: int):
    m = get_by_id(materia_id)
    if m is None:
        raise HTTPException(status_code=404, detail="Materia no encontrada")
    return m


@router.post("", status_code=status.HTTP_201_CREATED)
def api_create(materia: dict[str, Any]):
    created = create(materia)
    if created is None:
        raise HTTPException(status_code=409, detail="El codigo ya existe")
    return created


@router.put("/{materia_id}")
def api_update(materia_id: int, materia: dict[str, Any]):
    updated = update(materia_id, materia)
    if updated is None:
        raise HTTPException(status_code=404, detail="Materia no encontrada")
    if updated is False:
        raise HTTPException(status_code=409, detail="El codigo ya existe")
    return updated


@router.delete("/{materia_id}")
def api_delete(materia_id: int):
    ok = delete(materia_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Materia no encontrada")
    return {"ok": True}


@router.get("/buscar/")
def api_find_by_semestre(semestre: int):
    return find_by_semestre(semestre)


@router.get("/activas/")
def api_list_activas():
    return list_activas()


@router.get("/estadisticas/")
def api_estadisticas():
    return estadisticas()
