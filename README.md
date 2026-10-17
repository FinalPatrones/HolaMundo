# Hola Mundo — FastAPI

Servicio mínimo en FastAPI empaquetado con Docker.

## Endpoints


| Ruta      | Respuesta                                              |
|-----------|--------------------------------------------------------|
| `/`       | `{"mensaje": "Hola mundo"}`                            |
| `/health` | `{"status": "ok"}` (lo usa el `HEALTHCHECK` de Docker) |
| `/status` | nombre, versión, uptime, hora UTC, versión de Python   |
| `/docs`   | Swagger UI generado por FastAPI                        |

## Ejecutar

```bash
docker compose up --build -d
curl http://localhost:8000/
curl http://localhost:8000/health
curl http://localhost:8000/status
docker compose down
```
