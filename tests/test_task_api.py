from datetime import datetime, timedelta

from fastapi.testclient import TestClient

from app.main import app

BASE_URL = "/api/v1/task"

testapp = TestClient(app)

# handle time
FIXED_TIME = datetime(2025, 11, 7, 5, 30)
FIXED_TIME_STR = FIXED_TIME.strftime("%Y-%m-%d %H:%M")
FUTURE_TIME = FIXED_TIME + timedelta(minutes=30)
FUTURE_TIME_STR = FUTURE_TIME.strftime("%Y-%m-%d %H:%M")


class MockDateTime(datetime):
    """
    return a fixed time and date for testing. Used with monkeypatch
    """

    @classmethod
    def now(cls):
        return FIXED_TIME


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


def test_add_task(monkeypatch):
    task = {
        "name": "test",
        "detail": "test task 1",
    }

    monkeypatch.setattr("app.api.routes.task.datetime", MockDateTime)
    response = testapp.post(url=f"{BASE_URL}/new/", json=task)
    assert response.status_code == 200
    assert response.json() == {
        "message": "task added",
        "id": 1,
        "name": "test",
        "detail": "test task 1",
        "created": FIXED_TIME_STR,
        "completed": None,
        "due": None,
    }


def test_add_task_with_due_date(monkeypatch):
    task = {"name": "new test", "detail": "test task 2", "due": FUTURE_TIME_STR}

    monkeypatch.setattr("app.api.routes.task.datetime", MockDateTime)
    response = testapp.post(url=f"{BASE_URL}/new/", json=task)
    assert response.status_code == 200
    assert response.json() == {
        "message": "task added",
        "id": 2,
        "name": "new test",
        "detail": "test task 2",
        "created": FIXED_TIME_STR,
        "completed": None,
        "due": FUTURE_TIME_STR,
    }


def test_get_all_tasks():
    response = testapp.get(url=f"{BASE_URL}/all/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "all tasks",
        "tasks": [
            {
                "id": 1,
                "name": "test",
                "detail": "test task 1",
                "created": FIXED_TIME_STR,
                "completed": None,
                "due": None,
            },
            {
                "id": 2,
                "name": "new test",
                "detail": "test task 2",
                "created": FIXED_TIME_STR,
                "completed": None,
                "due": FUTURE_TIME_STR,
            },
        ],
    }


def test_set_task_completed(monkeypatch):
    task_id = 1
    monkeypatch.setattr("app.api.routes.task.datetime", MockDateTime)
    response = testapp.post(url=f"{BASE_URL}/{task_id}/complete/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "task completed",
        "id": task_id,
        "name": "test",
        "detail": "test task 1",
        "created": FIXED_TIME_STR,
        "completed": FIXED_TIME_STR,
        "due": None,
    }


def test_get_task_by_id():
    task_id = 1
    response = testapp.get(url=f"{BASE_URL}/{task_id}/")
    assert response.status_code == 200
    assert response.json() == {
        "id": task_id,
        "name": "test",
        "detail": "test task 1",
        "created": FIXED_TIME_STR,
        "completed": FIXED_TIME_STR,
        "due": None,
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
