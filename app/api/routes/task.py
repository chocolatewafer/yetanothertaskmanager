from datetime import datetime
from os import getenv
from typing import List, Optional

import dotenv
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.core.config import FRONTEND_URL, NOTIFICATION_ENABLED
from app.services.pushnotification import send_notification

router = APIRouter(prefix="/task", tags=["task"])

dotenv.load_dotenv("app/secrets/.env")
fcm_service_token = getenv("FCM_TOKEN")


class TaskCreate(BaseModel):
    """
    Validator for creating Tasks via APIs
    """

    name: str
    detail: Optional[str] = None
    due: Optional[datetime] = None


class Task(BaseModel):
    """
    Base model for Task that lives in the Server
    """

    id: int
    name: str
    detail: Optional[str] = None
    created: datetime
    completed: Optional[datetime] = None
    due: Optional[datetime] = None
    deleted: bool = False
    pre: int = 0


class BaseTaskResponse(BaseModel):
    """
    Base Validator for providing Task info Response to api calls
    """

    id: int
    name: str
    detail: Optional[str] = None
    created: Optional[str] = None
    completed: Optional[str] = None
    due: Optional[str] = None


class TaskResponse(BaseTaskResponse):
    """
    Validator for providing Task info in a response
    """

    message: str


class ListResponse(BaseModel):
    """
    Validator for providing Task info as a List response
    """

    message: str
    tasks: Optional[List[BaseTaskResponse]] = None


# Initializations
all_tasks: dict[int, Task] = {}
task_id_count = 1


# APIs
@router.get("/")
def info():
    """Info about the API"""
    if NOTIFICATION_ENABLED:
        send_notification(
            fcm_token=fcm_service_token,
            title="Yet Another Task Manager",
            body="The YATM API seems to be working!",
        )

    return {
        "message": "API working",
        "api_version": "v1",
        "api_name": "Yet Another Task Manager",
        "created": "2025",
        "developer": "chocolatewafer",
    }


@router.get("/all", response_model=ListResponse)
def get_all_tasks() -> ListResponse:
    if len(all_tasks) > 0:
        tasklist = []
        for t in all_tasks.values():
            if not t.deleted:
                created = t.created.strftime("%Y-%m-%d %H:%M") if t.created else None
                completed = (
                    t.completed.strftime("%Y-%m-%d %H:%M") if t.completed else None
                )
                due = t.due.strftime("%Y-%m-%d %H:%M") if t.due else None
                tasklist.append(
                    BaseTaskResponse(
                        id=t.id,
                        name=t.name,
                        detail=t.detail,
                        created=created,
                        completed=completed,
                        due=due,
                    )
                )

        response = ListResponse(message="all tasks", tasks=tasklist)
        return response

    raise HTTPException(status_code=404, detail="No tasks to show!")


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
    all_tasks[task_id_count] = new_task
    task_id_count += 1

    created = new_task.created.strftime("%Y-%m-%d %H:%M") if new_task.created else None
    completed = (
        new_task.completed.strftime("%Y-%m-%d %H:%M") if new_task.completed else None
    )
    due = new_task.due.strftime("%Y-%m-%d %H:%M") if new_task.due else None

    if NOTIFICATION_ENABLED:
        data = {"url": f"{FRONTEND_URL}/detail.html?id={new_task.id}"}
        send_notification(
            fcm_token=fcm_service_token,
            title="New Task Added!",
            body="Tap to see task details",
            payload=data,
        )

    return TaskResponse(
        message="task added",
        id=new_task.id,
        name=new_task.name,
        detail=new_task.detail,
        created=created,
        completed=completed,
        due=due,
    )


@router.patch("/{id}/complete")
def complete_task(id: int):
    if id in all_tasks.keys():
        if all_tasks[id].deleted:
            raise HTTPException(status_code=404, detail="Task not found!")
        elif not all_tasks[id].completed:
            all_tasks[id].completed = datetime.now()

            if NOTIFICATION_ENABLED:
                data = {"url": f"{FRONTEND_URL}/all.html"}
                print(data)
                send_notification(
                    fcm_token=fcm_service_token,
                    title="Task Completed!",
                    body="Tap to see all tasks",
                    payload=data,
                )

            return TaskResponse(
                message="task completed",
                id=all_tasks[id].id,
                name=all_tasks[id].name,
                detail=all_tasks[id].detail,
                created=all_tasks[id].created.strftime("%Y-%m-%d %H:%M"),
                completed=all_tasks[id].completed.strftime("%Y-%m-%d %H:%M")
                if all_tasks[id].completed
                else None,
                due=all_tasks[id].due.strftime("%Y-%m-%d %H:%M")
                if all_tasks[id].due
                else None,
            )
        raise HTTPException(status_code=500, detail="Task already completed")

    raise HTTPException(status_code=404, detail="Task not found!")


@router.get("/{id}", response_model=BaseTaskResponse)
def get_task_by_id(id: int) -> BaseTaskResponse:
    if id in all_tasks.keys():
        if not all_tasks[id].deleted:
            t = all_tasks[id]
            created = t.created.strftime("%Y-%m-%d %H:%M") if t.created else None
            completed = t.completed.strftime("%Y-%m-%d %H:%M") if t.completed else None
            due = t.due.strftime("%Y-%m-%d %H:%M") if t.due else None
            response = BaseTaskResponse(
                id=t.id,
                name=t.name,
                detail=t.detail,
                created=created,
                completed=completed,
                due=due,
            )
            return response

    raise HTTPException(status_code=404, detail="Task not found!")


@router.delete("/{id}/delete")
def del_task_by_id(id: int):
    if id in all_tasks.keys():
        all_tasks[id].deleted = True
        item = dict(message="task deleted", id=id, name=all_tasks[id].name)
        return item
    else:
        raise HTTPException(status_code=404, detail="Could not delete task!")
