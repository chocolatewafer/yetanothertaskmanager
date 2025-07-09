from app.main import app


from fastapi.testclient import TestClient
from pydantic import BaseModel

BASE_URL = '/api/v1/task'

testapp = TestClient(app)

def test_api_root_working():
    response = testapp.get(f'{BASE_URL}/')
    assert response.status_code == 200
    assert response.json() == {"message" : "API working", "api_version" : "v1","created" : "2025", "developer" : "chocolatewafer"}
