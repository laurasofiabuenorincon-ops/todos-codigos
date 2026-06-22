from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import TITLE, DESCRIPTION, VERSION
from routes.estudiantes import router as estudiantes_router

app = FastAPI(title=TITLE, description=DESCRIPTION, version=VERSION)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(estudiantes_router)

@app.get("/")
def inicio():
    return {"mensaje": "Microservicio de Estudiantes activo", "version": VERSION}