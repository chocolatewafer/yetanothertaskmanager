from datetime import datetime

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/task", tags=["task"])

all_tasks = []


class Task(BaseModel):
    id: int
    name: str
    detail: str
    created: datetime
    completed: datetime
    due: datetime


@router.get("/")
def info():
    return {
        "message": "API working",
        "api_version": "v1",
        "api_name": "Yet Another Task Manager",
        "created": "2025",
        "developer": "chocolatewafer",
    }


@router.get("/all")
def get_all_tasks():
    return all_tasks
