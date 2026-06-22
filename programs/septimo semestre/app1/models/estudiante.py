from pydantic import BaseModel
from typing import Optional


class Estudiante(BaseModel):
    id: Optional[int] = None
    nombre: str
    codigo: str
    semestre: str
    email: str
