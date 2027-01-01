"""Pydantic v2 request and response schemas for EV Smart AI."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class HealthResponse(BaseModel):
    status: str
    database: str
    models_loaded: bool
    supported_languages: List[str]


# --- Auth & User ---
class UserRegisterRequest(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=128)
    preferred_language: str = Field(default="English", max_length=40)
    vehicle_model: Optional[str] = Field(default=None, max_length=100)


class UserLoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserUpdateRequest(BaseModel):
    full_name: Optional[str] = Field(default=None, min_length=2, max_length=120)
    preferred_language: Optional[str] = Field(default=None, max_length=40)
    vehicle_model: Optional[str] = Field(default=None, max_length=100)


class ChangePasswordRequest(BaseModel):
    current_password: str = Field(..., min_length=1, max_length=128)
    new_password: str = Field(..., min_length=6, max_length=128)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: str
    role: str
    preferred_language: str
    vehicle_model: Optional[str] = None
    is_active: bool
    created_at: datetime


class AuthTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


# --- Chat ---
class ChatRequest(BaseModel):
    message: str = Field(..., max_length=4000)
    preferred_language: Optional[str] = Field(default=None, max_length=40)
    conversation_id: Optional[int] = None


class ChatResponse(BaseModel):
    conversation_id: int
    message_id: int
    original_message: str
    ai_response: str
    response: str
    predicted_category: str
    predicted_priority: str
    sentiment: str
    detected_language: str
    response_language: str
    confidence: Dict[str, float]
    needs_clarification: bool
    is_supported_language: bool
    status: str
    ticket_recommendation: bool = False
    ticket_intent: str = "troubleshooting"
    requires_confirmation: bool = False
    created_ticket_code: Optional[str] = None


class MessageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sender: str
    original_text: str
    language: str
    created_at: datetime
    predicted_category: Optional[str] = None
    predicted_priority: Optional[str] = None
    predicted_sentiment: Optional[str] = None
    overall_confidence: Optional[float] = None


class ConversationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    language: str
    created_at: datetime
    updated_at: datetime
    messages: List[MessageOut] = []


# --- Support Tickets ---
class TicketPredictRequest(BaseModel):
    subject: str = Field(..., min_length=2, max_length=100)
    description: str = Field(..., min_length=3, max_length=1000)
    preferred_language: Optional[str] = Field(default=None, max_length=40)


class TicketPredictResponse(BaseModel):
    predicted_category: str
    predicted_priority: str
    predicted_sentiment: str
    detected_language: str
    confidence: Dict[str, float]


class TicketCreateRequest(BaseModel):
    subject: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=3, max_length=1000)
    category: Optional[str] = Field(default=None, max_length=100)
    priority: Optional[str] = Field(default=None, max_length=30)
    sentiment: Optional[str] = Field(default=None, max_length=30)
    language: Optional[str] = Field(default=None, max_length=40)
    confidence: Optional[float] = Field(default=None, ge=0.0, le=1.0)
    conversation_id: Optional[int] = None


class TicketUpdateRequest(BaseModel):
    status: Optional[str] = Field(default=None, pattern="^(Open|In Progress|Resolved|Closed)$")
    priority: Optional[str] = Field(default=None, pattern="^(Low|Medium|High|Critical)$")
    category: Optional[str] = Field(default=None, max_length=100)
    admin_notes: Optional[str] = Field(default=None, max_length=2000)


class TicketOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    ticket_code: str
    user_id: Optional[int] = None
    conversation_id: Optional[int] = None
    subject: str
    description: str
    category: str
    priority: str
    sentiment: str
    language: str
    status: str
    confidence: float
    admin_notes: Optional[str] = None
    created_at: datetime
    updated_at: datetime


class TicketListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: List[TicketOut]


class AnalyticsSummaryResponse(BaseModel):
    total_tickets: int
    open_tickets: int
    in_progress_tickets: int
    resolved_tickets: int
    critical_tickets: int
    by_category: List[Dict[str, Any]]
    by_priority: List[Dict[str, Any]]
    by_language: List[Dict[str, Any]]
    by_sentiment: List[Dict[str, Any]]
    ticket_trends: List[Dict[str, Any]] = []
    recent_tickets: List[TicketOut]
    model_metadata: Optional[Dict[str, Any]] = None
