# Portfolio Tasks API

REST API de ejemplo para portafolio profesional, construida con FastAPI y Python.

## Caracteristicas

- Endpoint de salud en `/health`.
- CRUD basico de tareas en `/api/v1/tasks`.
- Documentacion interactiva en `/docs`.
- Pruebas automatizadas con pytest.
- Gestion de dependencias con uv.

## Ejecutar localmente

```powershell
uv sync
uv run uvicorn app.main:app --reload
```

La API quedara disponible en <http://127.0.0.1:8000>.

## Ejecutar pruebas

```powershell
uv run pytest
```
