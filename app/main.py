import os
import platform
import time
from datetime import datetime, timezone


from fastapi import FastAPI

APP_NAME = os.getenv("APP_NAME", "hola-mundo")
APP_VERSION = os.getenv("APP_VERSION", "0.1.0")
INICIO = time.monotonic()

app = FastAPI(title=APP_NAME, version=APP_VERSION)


@app.get("/")
def raiz():
    return {"mensaje": "Hola mundo"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/status")
def status():
    return {
        "servicio": APP_NAME,
        "version": APP_VERSION,
        "estado": "corriendo",
        "uptime_segundos": round(time.monotonic() - INICIO, 2),
        "hora_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "host": platform.node(),
    }
