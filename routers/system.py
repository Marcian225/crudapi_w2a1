from fastapi import APIRouter

router = APIRouter(tags=["system"])


@router.get("/")
async def root():
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}


@router.get("/health", summary="Health check endpoint")
async def health_check():
    return {"status": "ok"}
