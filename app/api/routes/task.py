from fastapi import APIRouter

router = APIRouter(prefix="/task", tags=["task"])


@router.get("/")
def info():
    return {
        "message": "API working",
        "api_version": "v1",
        "created": "2025",
        "developer": "chocolatewafer",
    }
