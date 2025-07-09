from fastapi import APIRouter

router = APIRouter(prefix="/task",tags=["task"])

@router.get('/')
def info():
    return {"API working"}