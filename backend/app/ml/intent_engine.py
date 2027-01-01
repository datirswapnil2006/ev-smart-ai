"""
Custom Ticket-Intent Detection and Smart Ticket Recommendation Engine.

Separates customer intention (general enquiry, troubleshooting, complaint,
unresolved issue, explicit ticket request, status enquiry, decline, confirm,
emergency) from ML issue priority so tickets are never recommended purely
because of High/Critical priority.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Tuple

_DECLINE_PATTERNS = (
    "no thanks",
    "not now",
    "maybe later",
    "no need",
    "don't create",
    "do not create",
    "skip",
    "cancel",
    "नहीं",
    "अभी नहीं",
    "نه",
    "فعلاً نه",
    "hayır",
)

_CONFIRM_PATTERNS = (
    "yes please",
    "yes create",
    "confirm",
    "go ahead",
    "please create",
    "sure create",
    "हाँ",
    "بله",
    "evet",
)

_EXPLICIT_TICKET_PATTERNS = (
    "create a support ticket",
    "create support ticket",
    "create a ticket",
    "open a ticket",
    "raise a complaint",
    "file a complaint",
    "register my issue",
    "log a ticket",
    "submit a ticket",
    "i want to raise a complaint",
    "टिकट बनाएं",
    "تیکت ثبت",
    "destek talebi oluştur",
)

_HUMAN_SUPPORT_PATTERNS = (
    "contact customer support",
    "talk to human",
    "speak to an agent",
    "human support",
    "customer care",
    "call support",
    "live agent",
)

_STATUS_ENQUIRY_PATTERNS = (
    "ticket status",
    "status of my ticket",
    "check my ticket",
    "track my ticket",
    "where is my ticket",
    "ev-",
)

_EMERGENCY_PATTERNS = (
    "smoke",
    "fire",
    "spark",
    "sparks",
    "burning smell",
    "smells like burning",
    "overheat",
    "overheating",
    "brake failure",
    "brakes failed",
    "brakes not working",
    "car crash",
    "vehicle crash",
    "accident",
    "دود",
    "آتش",
    "جرقه",
    "بوی سوختگی",
    "धुआं",
    "आग",
    "जलने",
)

_UNRESOLVED_PATTERNS = (
    "still not working",
    "tried everything",
    "nothing worked",
    "already tried",
    "issue persists",
    "problem continues",
    "days without",
    "multiple times",
    "not resolved",
    "stuck for",
)

_COMPLAINT_PATTERNS = (
    "complaint",
    "unacceptable",
    "disappointed",
    "worst service",
    "refund not received",
    "charged twice",
    "debited twice",
    "kept my vehicle",
)

_GENERAL_ENQUIRY_PATTERNS = (
    "what is",
    "what are",
    "how do i",
    "how to",
    "how much",
    "difference between",
    "is this normal",
    "recommended",
    "where can i",
    "when should",
    "چگونه",
    "چقدر",
    "آیا طبیعی است",
    "कैसे",
    "क्या है",
)


@dataclass
class IntentDecision:
    ticket_intent: str
    ticket_recommendation: bool
    requires_confirmation: bool


def detect_ticket_intent(message: str) -> str:
    """Classify the customer's conversational intent independently of ML priority."""
    text = (message or "").strip().lower()
    if not text:
        return "general_enquiry"

    # Exact short decline/confirm responses
    cleaned_short = re.sub(r"[^\w\s\u0600-\u06FF\u0900-\u0D7F]", "", text).strip()
    if cleaned_short in {"no", "nope", "nah", "नहीं", "نه", "hayır"} or any(p in text for p in _DECLINE_PATTERNS):
        return "decline_ticket"

    if cleaned_short in {"yes", "yep", "ok", "okay", "sure", "हाँ", "بله", "evet"} or any(p in text for p in _CONFIRM_PATTERNS):
        return "confirm_ticket"

    if any(p in text for p in _EXPLICIT_TICKET_PATTERNS):
        return "ticket_creation_request"

    if any(p in text for p in _HUMAN_SUPPORT_PATTERNS):
        return "human_support_request"

    if any(p in text for p in _STATUS_ENQUIRY_PATTERNS):
        return "ticket_status_enquiry"

    if any(p in text for p in _EMERGENCY_PATTERNS):
        return "emergency"

    if any(p in text for p in _UNRESOLVED_PATTERNS):
        return "unresolved_issue"

    if any(p in text for p in _COMPLAINT_PATTERNS):
        return "complaint"

    if any(p in text for p in _GENERAL_ENQUIRY_PATTERNS) or text.endswith("?"):
        # If it's a pure question without unresolved/emergency markers, treat as general_enquiry
        return "general_enquiry"

    return "troubleshooting"


def evaluate_ticket_recommendation(
    ticket_intent: str,
    previously_declined: bool = False,
) -> IntentDecision:
    """
    Determine whether to recommend creating a support ticket.

    Rules:
    - General enquiry, basic troubleshooting, and status enquiry -> False
    - Decline -> False
    - Explicit ticket/human support request -> True (even if previously declined)
    - Emergency, unresolved issue, or complaint -> True (unless previously declined)
    """
    if ticket_intent in {"ticket_creation_request", "human_support_request"}:
        return IntentDecision(
            ticket_intent=ticket_intent,
            ticket_recommendation=True,
            requires_confirmation=True,
        )

    if ticket_intent == "decline_ticket":
        return IntentDecision(
            ticket_intent=ticket_intent,
            ticket_recommendation=False,
            requires_confirmation=False,
        )

    if ticket_intent == "confirm_ticket":
        return IntentDecision(
            ticket_intent=ticket_intent,
            ticket_recommendation=True,
            requires_confirmation=False,
        )

    if ticket_intent in {"emergency", "unresolved_issue", "complaint"}:
        should_suggest = not previously_declined
        return IntentDecision(
            ticket_intent=ticket_intent,
            ticket_recommendation=should_suggest,
            requires_confirmation=should_suggest,
        )

    # general_enquiry, troubleshooting, ticket_status_enquiry
    return IntentDecision(
        ticket_intent=ticket_intent,
        ticket_recommendation=False,
        requires_confirmation=False,
    )
