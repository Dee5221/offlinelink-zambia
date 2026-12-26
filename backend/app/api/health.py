from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health_check() -> dict[str, str]:
    """Return process-level API health without implying database readiness."""
    return {"status": "ok", "service": "offlinelink-zambia-api"}
