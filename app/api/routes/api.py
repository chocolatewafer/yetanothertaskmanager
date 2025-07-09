from fastapi import APIRouter

from app.api.routes import task

router = APIRouter(prefix="/v1")
router.include_router(task.router)
