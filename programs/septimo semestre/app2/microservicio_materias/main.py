from fastapi import FastAPI
from fastapi import HTTPException
import requests
import os

app = FastAPI()

MICRO1_URL = os.getenv("MICRO1_URL", "http://localhost:8000")

@app.get("/")
def home():
    try:
        # Avoid waiting indefinitely when upstream service is down or hanging.
        respuesta = requests.get(MICRO1_URL, timeout=5)
        respuesta.raise_for_status()
        resultado = respuesta.json()
    except requests.exceptions.RequestException as exc:
        raise HTTPException(status_code=503, detail=f"Microservicio en 8000 no disponible: {exc}")
    resultado["mensaje"] = resultado["mensaje"] + " - mensaje modificado por micro2"
    return resultado
