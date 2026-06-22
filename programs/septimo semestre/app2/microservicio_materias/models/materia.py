from pydantic import BaseModel, Field
from typing import Optional


class Materia(BaseModel):
    id: Optional[int] = None
    nombre: str
    codigo: str
    creditos: int
    semestre: int = Field(..., ge=1, le=10)
    profesor: str
    activa: bool
