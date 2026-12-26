from fastapi import FastAPI

from app.api.health import router as health_router

app = FastAPI(
    title="OfflineLink Zambia API",
    description="Offline-first agricultural data collection and synchronization API.",
    version="0.1.0",
)

app.include_router(health_router, prefix="/api/v1")


@app.get("/health", include_in_schema=False, tags=["health"])
def unversioned_health_check() -> dict[str, str]:
    """Optional deployment convenience endpoint."""
    return {"status": "ok", "service": "offlinelink-zambia-api"}
