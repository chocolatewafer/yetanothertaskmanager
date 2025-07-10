from fastapi.testclient import TestClient

from app.main import app

BASE_URL = "/api/v1/task"

testapp = TestClient(app)


def test_api_root_working():
    response = testapp.get(f"{BASE_URL}/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "API working",
        "api_version": "v1",
        "created": "2025",
        "developer": "chocolatewafer",
    }


def test_add_task():
    response = testapp.post(url=f"{BASE_URL}/new/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "task added",
        "task_id": "0",
        "task_completed": "False",
        "date": "2025-07-10",
        "time": "",
    }


def test_get_all_tasks():
    response = testapp.get(url=f"{BASE_URL}/all/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "all tasks",
        "tasks": [
            {
                "id": "1",
                "detail": "test task 1",
                "task_completed": False,
                "date": "2025-07-10",
                "time": "",
            },
            {
                "id": "2",
                "detail": "test task 2",
                "task_completed": False,
                "date": "2025-07-10",
                "time": "",
            },
        ],
    }
