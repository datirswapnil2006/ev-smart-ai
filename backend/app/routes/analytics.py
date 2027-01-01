"""Analytics & Model Performance Monitoring routes (including RBAC-protected Admin Summary)."""

from __future__ import annotations

from collections import Counter
from sqlalchemy import func
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends

from app.database import get_db
from app.models import SupportTicket, User
from app.schemas.schemas import AnalyticsSummaryResponse, TicketOut
from app.services.ml_service import load_model_metadata
from app.utils.security import require_admin

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])


def _group_counts(db: Session, column):
    rows = db.query(column, func.count(SupportTicket.id)).group_by(column).all()
    return [{"name": str(name), "value": int(count)} for name, count in rows]


def _build_summary(db: Session) -> AnalyticsSummaryResponse:
    total = db.query(SupportTicket).count()
    open_count = db.query(SupportTicket).filter(SupportTicket.status == "Open").count()
    in_prog = db.query(SupportTicket).filter(SupportTicket.status == "In Progress").count()
    resolved = db.query(SupportTicket).filter(SupportTicket.status.in_(["Resolved", "Closed"])).count()
    critical = db.query(SupportTicket).filter(SupportTicket.priority == "Critical").count()

    all_dates = [
        t.created_at.strftime("%Y-%m-%d")
        for t in db.query(SupportTicket.created_at).all()
        if t.created_at is not None
    ]
    date_counts = Counter(all_dates)
    trends = [{"date": d, "tickets": c} for d, c in sorted(date_counts.items())]

    recent = db.query(SupportTicket).order_by(SupportTicket.created_at.desc()).limit(8).all()

    return AnalyticsSummaryResponse(
        total_tickets=total,
        open_tickets=open_count,
        in_progress_tickets=in_prog,
        resolved_tickets=resolved,
        critical_tickets=critical,
        by_category=_group_counts(db, SupportTicket.category),
        by_priority=_group_counts(db, SupportTicket.priority),
        by_language=_group_counts(db, SupportTicket.language),
        by_sentiment=_group_counts(db, SupportTicket.sentiment),
        ticket_trends=trends,
        recent_tickets=[TicketOut.model_validate(t) for t in recent],
        model_metadata=load_model_metadata(),
    )


@router.get("/summary", response_model=AnalyticsSummaryResponse)
def get_analytics_summary(db: Session = Depends(get_db)) -> AnalyticsSummaryResponse:
    return _build_summary(db)


@router.get("/admin-summary", response_model=AnalyticsSummaryResponse)
def get_admin_analytics_summary(
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
) -> AnalyticsSummaryResponse:
    """Role-protected administrator analytics endpoint."""
    return _build_summary(db)
