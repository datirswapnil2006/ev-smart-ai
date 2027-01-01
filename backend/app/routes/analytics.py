"""Analytics & Model Performance Monitoring routes (authenticated & user-scoped)."""

from __future__ import annotations

from collections import Counter
from typing import Optional
from sqlalchemy import func
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends

from app.database import get_db
from app.models import SupportTicket, User
from app.schemas.schemas import AnalyticsSummaryResponse, TicketOut
from app.services.ml_service import load_model_metadata
from app.utils.security import get_current_user, require_admin

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])


def _group_counts(db: Session, column, user_id: Optional[int] = None):
    q = db.query(column, func.count(SupportTicket.id))
    if user_id is not None:
        q = q.filter(SupportTicket.user_id == user_id)
    rows = q.group_by(column).all()
    return [{"name": str(name), "value": int(count)} for name, count in rows]


def _build_summary(db: Session, user_id: Optional[int] = None) -> AnalyticsSummaryResponse:
    base = db.query(SupportTicket)
    if user_id is not None:
        base = base.filter(SupportTicket.user_id == user_id)

    total = base.count()
    open_count = base.filter(SupportTicket.status == "Open").count()
    in_prog = base.filter(SupportTicket.status == "In Progress").count()
    resolved = base.filter(SupportTicket.status.in_(["Resolved", "Closed"])).count()
    critical = base.filter(SupportTicket.priority == "Critical").count()

    date_query = db.query(SupportTicket.created_at)
    if user_id is not None:
        date_query = date_query.filter(SupportTicket.user_id == user_id)
    all_dates = [t.created_at.strftime("%Y-%m-%d") for t in date_query.all() if t.created_at is not None]
    date_counts = Counter(all_dates)
    trends = [{"date": d, "tickets": c} for d, c in sorted(date_counts.items())]

    recent = base.order_by(SupportTicket.created_at.desc()).limit(8).all()

    return AnalyticsSummaryResponse(
        total_tickets=total,
        open_tickets=open_count,
        in_progress_tickets=in_prog,
        resolved_tickets=resolved,
        critical_tickets=critical,
        by_category=_group_counts(db, SupportTicket.category, user_id=user_id),
        by_priority=_group_counts(db, SupportTicket.priority, user_id=user_id),
        by_language=_group_counts(db, SupportTicket.language, user_id=user_id),
        by_sentiment=_group_counts(db, SupportTicket.sentiment, user_id=user_id),
        ticket_trends=trends,
        recent_tickets=[TicketOut.model_validate(t) for t in recent],
        model_metadata=load_model_metadata(),
    )


@router.get("/summary", response_model=AnalyticsSummaryResponse)
def get_analytics_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> AnalyticsSummaryResponse:
    scoped_user_id = None if current_user.role == "admin" else current_user.id
    return _build_summary(db, user_id=scoped_user_id)


@router.get("/admin-summary", response_model=AnalyticsSummaryResponse)
def get_admin_analytics_summary(
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
) -> AnalyticsSummaryResponse:
    """Role-protected administrator analytics endpoint."""
    return _build_summary(db, user_id=None)
