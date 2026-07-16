from fastapi import APIRouter

health = APIRouter(
    prefix="/health",
    tags=["Health"]
)

@health.get("/")
def get_health():
    return {
        "message": "Sever is running..."
    }