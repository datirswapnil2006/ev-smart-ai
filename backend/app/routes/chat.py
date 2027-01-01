"""AI Support Chat and Conversation History routes with Guest & Authenticated isolation."""

from __future__ import annotations

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Conversation, Message, ModelPrediction, User
from app.schemas.schemas import ChatRequest, ChatResponse, ConversationOut, MessageOut
from app.services.ml_service import get_prediction_engine
from app.utils.security import get_current_user, get_optional_user

router = APIRouter(prefix="/api", tags=["Chat & Conversations"])


def _serialize_conversation(conv: Conversation) -> ConversationOut:
    msgs: List[MessageOut] = []
    for m in conv.messages:
        pred = m.prediction
        msgs.append(
            MessageOut(
                id=m.id,
                sender=m.sender,
                original_text=m.original_text,
                language=m.language,
                created_at=m.created_at,
                predicted_category=pred.predicted_category if pred else None,
                predicted_priority=pred.predicted_priority if pred else None,
                predicted_sentiment=pred.predicted_sentiment if pred else None,
                overall_confidence=pred.overall_confidence if pred else None,
            )
        )
    return ConversationOut(
        id=conv.id,
        title=conv.title,
        language=conv.language,
        created_at=conv.created_at,
        updated_at=conv.updated_at,
        messages=msgs,
    )


@router.post("/chat", response_model=ChatResponse)
def chat_with_ai(
    payload: ChatRequest,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
) -> ChatResponse:
    engine = get_prediction_engine()
    pred = engine.predict(payload.message, preferred_language=payload.preferred_language)

    # Guest users receive temporary in-session ML responses without DB persistence
    if current_user is None:
        return ChatResponse(
            conversation_id=0,
            message_id=0,
            original_message=pred.original_message,
            ai_response=pred.suggested_response,
            predicted_category=pred.predicted_category,
            predicted_priority=pred.predicted_priority,
            sentiment=pred.predicted_sentiment,
            detected_language=pred.detected_language,
            response_language=pred.response_language,
            confidence={
                "category": pred.category_confidence,
                "priority": pred.priority_confidence,
                "sentiment": pred.sentiment_confidence,
                "overall": pred.overall_confidence,
            },
            needs_clarification=pred.needs_clarification,
            is_supported_language=pred.is_supported_language,
            status=pred.status,
        )

    conv: Optional[Conversation] = None
    if payload.conversation_id is not None and payload.conversation_id > 0:
        conv = db.query(Conversation).filter(Conversation.id == payload.conversation_id).first()
        if conv is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found",
            )
        if conv.user_id != current_user.id and current_user.role != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to access this conversation",
            )

    if conv is None:
        title_snippet = (
            (payload.message.strip()[:60] + "...")
            if len(payload.message.strip()) > 60
            else payload.message.strip()
        )
        conv = Conversation(
            user_id=current_user.id,
            title=title_snippet or "New EV Support Chat",
            language=pred.response_language,
        )
        db.add(conv)
        db.flush()

    customer_msg = Message(
        conversation_id=conv.id,
        sender="customer",
        original_text=payload.message,
        language=pred.detected_language,
    )
    db.add(customer_msg)
    db.flush()

    prediction_row = ModelPrediction(
        message_id=customer_msg.id,
        predicted_category=pred.predicted_category,
        predicted_priority=pred.predicted_priority,
        predicted_sentiment=pred.predicted_sentiment,
        detected_language=pred.detected_language,
        category_confidence=pred.category_confidence,
        priority_confidence=pred.priority_confidence,
        sentiment_confidence=pred.sentiment_confidence,
        overall_confidence=pred.overall_confidence,
        status=pred.status,
    )
    db.add(prediction_row)

    ai_msg = Message(
        conversation_id=conv.id,
        sender="ai",
        original_text=pred.suggested_response,
        language=pred.response_language,
    )
    db.add(ai_msg)
    db.commit()
    db.refresh(customer_msg)

    return ChatResponse(
        conversation_id=conv.id,
        message_id=customer_msg.id,
        original_message=pred.original_message,
        ai_response=pred.suggested_response,
        predicted_category=pred.predicted_category,
        predicted_priority=pred.predicted_priority,
        sentiment=pred.predicted_sentiment,
        detected_language=pred.detected_language,
        response_language=pred.response_language,
        confidence={
            "category": pred.category_confidence,
            "priority": pred.priority_confidence,
            "sentiment": pred.sentiment_confidence,
            "overall": pred.overall_confidence,
        },
        needs_clarification=pred.needs_clarification,
        is_supported_language=pred.is_supported_language,
        status=pred.status,
    )


@router.get("/conversations", response_model=List[ConversationOut])
def list_conversations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> List[ConversationOut]:
    query = db.query(Conversation)
    if current_user.role != "admin":
        query = query.filter(Conversation.user_id == current_user.id)
    conversations = query.order_by(Conversation.updated_at.desc()).limit(50).all()
    return [_serialize_conversation(c) for c in conversations]


@router.get("/conversations/{conversation_id}", response_model=ConversationOut)
def get_conversation(
    conversation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> ConversationOut:
    conv = db.query(Conversation).filter(Conversation.id == conversation_id).first()
    if not conv:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conversation not found")
    if conv.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    return _serialize_conversation(conv)


@router.delete("/conversations/{conversation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_conversation(
    conversation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> None:
    conv = db.query(Conversation).filter(Conversation.id == conversation_id).first()
    if not conv:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conversation not found")
    if conv.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    db.delete(conv)
    db.commit()
