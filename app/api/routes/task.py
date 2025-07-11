from datetime import datetime
from typing import Optional

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/task", tags=["task"])

all_tasks = []
task_id_count = 1


class TaskCreate(BaseModel):
    """
    Validator for creating Tasks via APIs
    """

    name: str
    detail: Optional[str] = None
    due: Optional[datetime] = None


class Task(BaseModel):
    """
    Base validator for a Task with all fields
    """

    id: int
    name: str
    detail: Optional[str] = None
    created: datetime
    completed: Optional[datetime] = None
    due: Optional[datetime] = None
    deleted: bool = False
    pre: int = 0


class TaskResponse(BaseModel):
    """
    Validator for providing Task info in a response
    """

    message: str
    id: int
    name: str
    detail: Optional[str] = None
    created: Optional[str] = None
    completed: Optional[str] = None
    due: Optional[str] = None


@router.get("/")
def info():
    """Info about the API"""
    return {
        "message": "API working",
        "api_version": "v1",
        "api_name": "Yet Another Task Manager",
        "created": "2025",
        "developer": "chocolatewafer",
    }


@router.get("/all")
def get_all_tasks():
    if len(all_tasks) > 0:
        return all_tasks
    return {"message": "No tasks to show!"}


@router.post("/new", response_model=TaskResponse)
def add_new_task(task: TaskCreate) -> TaskResponse:
    global task_id_count

    new_task = Task(
        id=task_id_count,
        name=task.name,
        detail=task.detail,
        created=datetime.now(),
        completed=None,
        due=task.due,
    )
    all_tasks.append(new_task)
    task_id_count += 1

    created = new_task.created.strftime("%Y-%m-%d %H:%M") if new_task.created else None
    completed = (
        new_task.completed.strftime("%Y-%m-%d %H:%M") if new_task.completed else None
    )
    due = new_task.due.strftime("%Y-%m-%d %H:%M") if new_task.due else None

    return TaskResponse(
        message="task added",
        id=new_task.id,
        name=new_task.name,
        detail=new_task.detail,
        created=created,
        completed=completed,
        due=due,
    )
