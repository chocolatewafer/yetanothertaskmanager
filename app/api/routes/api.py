from fastapi import APIRouter

from app.api.routes import task
from app.core.config import API_VERSION_PREFIX

router = APIRouter(prefix=API_VERSION_PREFIX)
router.include_router(task.router)
