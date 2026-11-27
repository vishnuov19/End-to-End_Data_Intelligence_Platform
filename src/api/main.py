from datetime import datetime, timezone
from fastapi import FastAPI
from src.api.routes import router

app = FastAPI(
    title="Data Intelligence Platform",
    description="An end-to-end data processing and analytics platform",
    version="0.1.0",
)

app.include_router(router)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "data-intelligence-platform",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }