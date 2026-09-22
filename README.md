# API de tareas con FastAPI

API REST de ejemplo para un portafolio profesional, construida con FastAPI y Python.

## Caracteristicas

- Endpoint de salud en `/health`.
- Operaciones de creación, consulta y eliminación de tareas en `/api/v1/tasks`.
- Documentación interactiva en `/docs`.
- Mensajes de error y pruebas en español.
- Pruebas automatizadas con pytest.
- Gestion de dependencias con uv.

## Ejecutar localmente

```powershell
uv sync
uv run uvicorn app.main:app --reload
```

La API quedará disponible en <http://127.0.0.1:8000>.

## Ejecutar pruebas

```powershell
uv run pytest
```

## Contrato principal

El contrato conserva los nombres técnicos `Task`, `TaskCreate`, `id`, `title` y `completed` para mantener una API estable. Las respuestas de error dirigidas al usuario están redactadas en español.

### Crear una tarea

```powershell
Invoke-RestMethod -Method Post http://127.0.0.1:8000/api/v1/tasks -ContentType 'application/json' -Body '{"title":"Documentar la API"}'
```
