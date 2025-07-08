from fastapi import APIRouter

app = APIRouter(prefix="/task",tags=["task"])

@app.get('/')
def info():
    return {"API working"}