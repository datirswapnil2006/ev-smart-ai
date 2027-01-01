"""Support Tickets CRUD routes with strict user authentication & ownership checks."""

from __future__ import annotations

import uuid
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import SupportTicket, TicketCategory, User
from app.schemas.schemas import (
    TicketCreateRequest,
    TicketListResponse,
    TicketOut,
    TicketPredictRequest,
    TicketPredictResponse,
    TicketUpdateRequest,
)
from app.services.ml_service import get_prediction_engine
from app.utils.security import get_current_user, require_admin

router = APIRouter(prefix="/api/tickets", tags=["Support Tickets"])


@router.post("/predict", response_model=TicketPredictResponse)
def predict_ticket_fields(
    payload: TicketPredictRequest,
    _current_user: User = Depends(get_current_user),
) -> TicketPredictResponse:
    """Predict category, priority, and sentiment for New Ticket form preview without creating a ticket."""
    engine = get_prediction_engine()
    pred = engine.predict(
        f"{payload.subject.strip()}. {payload.description.strip()}",
        preferred_language=payload.preferred_language,
    )
    return TicketPredictResponse(
        predicted_category=pred.predicted_category,
        predicted_priority=pred.predicted_priority,
        predicted_sentiment=pred.predicted_sentiment,
        detected_language=pred.detected_language,
        confidence={
            "category": pred.category_confidence,
            "priority": pred.priority_confidence,
            "sentiment": pred.sentiment_confidence,
            "overall": pred.overall_confidence,
        },
    )


@router.post("", response_model=TicketOut, status_code=status.HTTP_201_CREATED)
def create_ticket(
    payload: TicketCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TicketOut:
    category = payload.category
    priority = payload.priority
    sentiment = payload.sentiment
    language = payload.language
    confidence = payload.confidence

    if not category or not priority or not sentiment or not language or confidence is None:
        engine = get_prediction_engine()
        pred = engine.predict(f"{payload.subject}. {payload.description}", preferred_language=payload.language)
        category = category or pred.predicted_category
        priority = priority or pred.predicted_priority
        sentiment = sentiment or pred.predicted_sentiment
        language = language or pred.detected_language
        confidence = confidence if confidence is not None else pred.overall_confidence

    if payload.conversation_id and payload.conversation_id > 0:
        existing = (
            db.query(SupportTicket)
            .filter(
                SupportTicket.conversation_id == payload.conversation_id,
                SupportTicket.user_id == current_user.id,
                SupportTicket.status == "Open",
            )
            .first()
        )
        if existing:
            return TicketOut.model_validate(existing)

    cat_row = db.query(TicketCategory).filter(TicketCategory.name == category).first()
    ticket_code = f"EV-{uuid.uuid4().hex[:8].upper()}"

    ticket = SupportTicket(
        ticket_code=ticket_code,
        user_id=current_user.id,
        conversation_id=payload.conversation_id if payload.conversation_id and payload.conversation_id > 0 else None,
        category_id=cat_row.id if cat_row else None,
        subject=payload.subject.strip(),
        description=payload.description.strip(),
        category=category,
        priority=priority,
        sentiment=sentiment,
        language=language,
        status="Open",
        confidence=float(confidence),
    )
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return TicketOut.model_validate(ticket)


@router.get("", response_model=TicketListResponse)
def list_tickets(
    search: Optional[str] = Query(default=None),
    category: Optional[str] = Query(default=None),
    priority: Optional[str] = Query(default=None),
    ticket_status: Optional[str] = Query(default=None, alias="status"),
    language: Optional[str] = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TicketListResponse:
    query = db.query(SupportTicket)

    if current_user.role != "admin":
        query = query.filter(SupportTicket.user_id == current_user.id)

    if search:
        like_term = f"%{search.strip()}%"
        query = query.filter(
            or_(
                SupportTicket.ticket_code.ilike(like_term),
                SupportTicket.subject.ilike(like_term),
                SupportTicket.description.ilike(like_term),
            )
        )
    if category:
        query = query.filter(SupportTicket.category == category)
    if priority:
        query = query.filter(SupportTicket.priority == priority)
    if ticket_status:
        query = query.filter(SupportTicket.status == ticket_status)
    if language:
        query = query.filter(SupportTicket.language == language)

    total = query.count()
    items = (
        query.order_by(SupportTicket.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return TicketListResponse(
        total=total,
        page=page,
        page_size=page_size,
        items=[TicketOut.model_validate(item) for item in items],
    )


@router.get("/{ticket_id}", response_model=TicketOut)
def get_ticket(
    ticket_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TicketOut:
    ticket = db.query(SupportTicket).filter(SupportTicket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Support ticket not found")
    if ticket.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    return TicketOut.model_validate(ticket)


@router.patch("/{ticket_id}", response_model=TicketOut)
def update_ticket(
    ticket_id: int,
    payload: TicketUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TicketOut:
    ticket = db.query(SupportTicket).filter(SupportTicket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Support ticket not found")
    if ticket.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")

    if payload.status is not None:
        ticket.status = payload.status
    if payload.priority is not None:
        ticket.priority = payload.priority
    if payload.category is not None:
        ticket.category = payload.category
    if payload.admin_notes is not None:
        ticket.admin_notes = payload.admin_notes

    db.commit()
    db.refresh(ticket)
    return TicketOut.model_validate(ticket)


@router.patch("/{ticket_id}/admin", response_model=TicketOut)
def admin_update_ticket(
    ticket_id: int,
    payload: TicketUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
) -> TicketOut:
    """Role-protected administrator ticket management endpoint."""
    return update_ticket(ticket_id=ticket_id, payload=payload, db=db, current_user=current_user)
