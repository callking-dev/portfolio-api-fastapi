from typing import Annotated

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="API de tareas del portafolio",
    version="0.1.0",
    description="API REST pequeña construida con FastAPI para un portafolio profesional.",
)


class TaskCreate(BaseModel):
    """Datos necesarios para crear una tarea."""

    title: str = Field(min_length=1, max_length=120)
    completed: bool = False


class Task(TaskCreate):
    """Tarea persistida con su identificador."""

    id: int


tasks: list[Task] = []


@app.get("/health")
def health_check() -> dict[str, str]:
    """Comprueba que la API esté disponible."""

    return {"status": "ok"}


@app.get("/api/v1/tasks", response_model=list[Task])
def list_tasks() -> list[Task]:
    """Devuelve todas las tareas almacenadas en memoria."""

    return tasks


@app.post("/api/v1/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate) -> Task:
    """Crea una tarea y asigna un identificador secuencial."""

    task = Task(id=len(tasks) + 1, **task_data.model_dump())
    tasks.append(task)
    return task


@app.get("/api/v1/tasks/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarea no encontrada")


@app.delete("/api/v1/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: Annotated[int, Field(gt=0)]) -> None:
    """Elimina una tarea existente por su identificador."""

    for index, task in enumerate(tasks):
        if task.id == task_id:
            tasks.pop(index)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarea no encontrada")
