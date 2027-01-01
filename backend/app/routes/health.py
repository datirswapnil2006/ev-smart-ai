"""Health check endpoint."""

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import get_db
from app.ml.language_config import SUPPORTED_LANGUAGES
from app.schemas.schemas import HealthResponse
from app.services.ml_service import get_prediction_engine

router = APIRouter(prefix="/api", tags=["Health"])


@router.get("/health", response_model=HealthResponse)
def health_check(db: Session = Depends(get_db)) -> HealthResponse:
    db_status = "ok"
    try:
        db.execute(text("SELECT 1"))
    except Exception:
        db_status = "error"

    engine = get_prediction_engine()
    return HealthResponse(
        status="ok" if db_status == "ok" and engine.is_loaded else "degraded",
        database=db_status,
        models_loaded=engine.is_loaded,
        supported_languages=SUPPORTED_LANGUAGES,
    )
