from fastapi import FastAPI

from app.api.routes import api
from app.core.config import API_PREFIX

app = FastAPI()
app.include_router(api.router, prefix=API_PREFIX)
