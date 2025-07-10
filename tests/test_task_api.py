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
        "date": "2025-07-09",
        "time": "",
    }
