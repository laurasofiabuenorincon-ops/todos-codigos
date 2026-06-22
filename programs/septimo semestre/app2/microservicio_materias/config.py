SERVICE_NAME = "Microservicio de Materias"
VERSION = "1.0.0"
PORT = 8001
PREFIX = "/materias"

import os

MICRO1_URL = os.getenv("MICRO1_URL", "http://localhost:8000")