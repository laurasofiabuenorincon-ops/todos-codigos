from fastapi import APIRouter, HTTPException
from typing import List
from models.estudiante import Estudiante
from services.estudiante_service import (
    listar_estudiantes,
    crear_estudiante,
    obtener_estudiante,
    actualizar_estudiante,
    eliminar_estudiante,
    buscar_por_semestre,
)

router = APIRouter(prefix="/estudiantes", tags=["Estudiantes"])


@router.get("/", response_model=List[Estudiante])
def listar():
    return listar_estudiantes()


@router.post("/", response_model=Estudiante, status_code=201)
def crear(estudiante: Estudiante):
    creado = crear_estudiante(estudiante)
    return creado


@router.get("/buscar/", response_model=List[Estudiante])
def buscar(semestre: str):
    return buscar_por_semestre(semestre)


@router.get("/{id}", response_model=Estudiante)
def obtener(id: int):
    est = obtener_estudiante(id)
    if est is None:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return est


@router.put("/{id}", response_model=Estudiante)
def actualizar(id: int, estudiante: Estudiante):
    actualizado = actualizar_estudiante(id, estudiante)
    if actualizado is None:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return actualizado


@router.delete("/{id}", status_code=204)
def eliminar(id: int):
    ok = eliminar_estudiante(id)
    if not ok:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return {"mensaje": f"Estudiante con id {id} ha sido eliminado"}
