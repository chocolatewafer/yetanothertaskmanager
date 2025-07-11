from datetime import datetime

from fastapi.testclient import TestClient

from app.main import app

BASE_URL = "/api/v1/task"

testapp = TestClient(app)


def test_api_root_working():
    """
    test the API root is working or not. The root is usually at URL/api/version/task/
    """
    response = testapp.get(f"{BASE_URL}/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "API working",
        "api_version": "v1",
        "api_name": "Yet Another Task Manager",
        "created": "2025",
        "developer": "chocolatewafer",
    }


def test_add_task():
    task = {
        "name": "test",
        "detail": "test task 1",
    }
    response = testapp.post(url=f"{BASE_URL}/new/", json=task)
    assert response.status_code == 200
    assert response.json() == {
        "message": "task added",
        "id": 1,
        "name": "test",
        "detail": "test task 1",
        "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "completed": None,
        "due": None,
    }


def test_get_all_tasks():
    response = testapp.get(url=f"{BASE_URL}/all/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "all tasks",
        "tasks": [
            {
                "id": "1",
                "name": "test",
                "detail": "test task 1",
                "created": "",
                "completed": "",
                "due": "",
            },
            {
                "id": "2",
                "name": "new test",
                "detail": "test task 2",
                "created": "",
                "completed": "",
                "due": "",
            },
        ],
    }


def test_set_task_completed():
    task_id = 1
    response = testapp.post(url=f"{BASE_URL}/{task_id}/complete/")
    assert response.status_code == 200
    assert response.json() == {
        "id": f"{task_id}",
        "name": "test",
        "detail": "test task 1",
        "created": "2025-07-10",
        "completed": "",
        "due": "",
    }


def test_delete_task():
    task_id = 1
    response = testapp.post(url=f"{BASE_URL}/{task_id}/delete/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "task deleted",
        "id": f"{task_id}",
        "detail": "test task 1",
        "name": "test",
    }
