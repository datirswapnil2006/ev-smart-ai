"""FastAPI application entry point for EV Smart AI."""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import settings
from app.database import Base, SessionLocal, engine
from app.models import TicketCategory
from app.routes import analytics, auth, chat, health, tickets
from app.services.ml_service import get_prediction_engine
from app.utils.rate_limit import RateLimitMiddleware

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("ev_smart_ai")

DEFAULT_CATEGORIES = [
    ("Battery Issues", "Traction battery drain, thermal alerts, BMS faults, SOC drops", 12),
    ("Charging Issues", "Wallbox, DC fast charging, onboard charger, port latch issues", 12),
    ("Payment and Billing", "Wallet debits, GST invoices, UPI mandates, refunds", 24),
    ("Software and Application Issues", "Mobile app crashes, OTA updates, digital key, sync", 24),
    ("Vehicle Performance", "Limp mode, regen braking, motor noise, steering/drivetrain", 8),
    ("Service and Maintenance", "Periodic inspections, warranty, workshop updates", 48),
]


def seed_default_categories() -> None:
    db = SessionLocal()
    try:
        if db.query(TicketCategory).count() == 0:
            for name, desc, sla in DEFAULT_CATEGORIES:
                db.add(TicketCategory(name=name, description=desc, sla_hours=sla))
            db.commit()
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing database tables and default EV ticket categories...")
    Base.metadata.create_all(bind=engine)
    seed_default_categories()

    logger.info("Loading custom ML models from %s...", settings.MODELS_DIR)
    get_prediction_engine()
    logger.info("EV Smart AI backend startup complete.")
    yield
    logger.info("EV Smart AI backend shutting down.")


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=(
        "Multilingual Electric Vehicle Customer Support API powered exclusively "
        "by custom-trained Scikit-learn ML models (no external LLM APIs)."
    ),
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(RateLimitMiddleware, max_requests=120, window_seconds=60)


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error on %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error. Please try again later."},
    )


@app.get("/", tags=["Root"])
def read_root():
    return {
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "status": "running",
        "docs_url": "/docs",
        "health_url": "/api/health",
        "frontend_url": "http://localhost:5173",
    }


app.include_router(health.router)
app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(tickets.router)
app.include_router(analytics.router)
