from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    description="Offline-first agricultural data collection and synchronization API.",
    version="0.1.0",
)

app.include_router(health_router, prefix="/api/v1")


@app.get("/health", include_in_schema=False, tags=["health"])
def unversioned_health_check() -> dict[str, str]:
    """Optional deployment convenience endpoint."""
    return {"status": "ok", "service": "offlinelink-zambia-api"}
