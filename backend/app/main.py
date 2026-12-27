from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.v1.farmers import router as farmers_router
from app.api.v1.farms import router as farms_router
from app.api.v1.crops import router as crops_router
from app.api.v1.observations import router as observations_router
from app.core.config import settings
from app.core.exceptions import register_exception_handlers

app = FastAPI(
    title=settings.app_name,
    description="Offline-first agricultural data collection and synchronization API.",
    version="0.1.0",
)

app.include_router(health_router, prefix="/api/v1")
app.include_router(farmers_router, prefix="/api/v1")
app.include_router(farms_router, prefix="/api/v1")
app.include_router(crops_router, prefix="/api/v1")
app.include_router(observations_router, prefix="/api/v1")

register_exception_handlers(app)

@app.get("/health", include_in_schema=False, tags=["health"])
def unversioned_health_check() -> dict[str, str]:
    """Optional deployment convenience endpoint."""
    return {"status": "ok", "service": "offlinelink-zambia-api"}