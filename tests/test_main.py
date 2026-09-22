from fastapi.testclient import TestClient

from app.main import app, tasks

client = TestClient(app)


def setup_function() -> None:
    tasks.clear()


def test_health_check() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_get_task() -> None:
    create_response = client.post(
        "/api/v1/tasks",
        json={"title": "Documentar la API"},
    )

    assert create_response.status_code == 201
    task = create_response.json()
    assert task["id"] == 1
    assert task["completed"] is False

    get_response = client.get("/api/v1/tasks/1")

    assert get_response.status_code == 200
    assert get_response.json() == task


def test_missing_task_returns_not_found() -> None:
    response = client.get("/api/v1/tasks/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Tarea no encontrada"
