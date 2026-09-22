from typing import Annotated

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Portfolio Tasks API",
    version="0.1.0",
    description="A small REST API built with FastAPI for a developer portfolio.",
)


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    completed: bool = False


class Task(TaskCreate):
    id: int


tasks: list[Task] = []


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/v1/tasks", response_model=list[Task])
def list_tasks() -> list[Task]:
    return tasks


@app.post("/api/v1/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate) -> Task:
    task = Task(id=len(tasks) + 1, **task_data.model_dump())
    tasks.append(task)
    return task


@app.get("/api/v1/tasks/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")


@app.delete("/api/v1/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: Annotated[int, Field(gt=0)]) -> None:
    for index, task in enumerate(tasks):
        if task.id == task_id:
            tasks.pop(index)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
