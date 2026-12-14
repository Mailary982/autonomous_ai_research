from fastapi import APIRouter, Depends, Response
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.observability.metrics import metrics_registry

router = APIRouter(tags=["health"])


@router.get("/live")
def liveness() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/ready")
def readiness(db: Session = Depends(get_db)) -> dict[str, str]:
    db.execute(text("SELECT 1"))
    return {
        "status": "ready",
        "database": "ok",
    }


metrics_router = APIRouter(tags=["observability"])


@metrics_router.get("/metrics")
def get_metrics(format: str = "prometheus") -> Response:
    if format == "json":
        import json

        return Response(
            content=json.dumps(metrics_registry.snapshot()),
            media_type="application/json",
        )
    return Response(
        content=metrics_registry.to_prometheus(),
        media_type="text/plain; version=0.0.4",
    )
