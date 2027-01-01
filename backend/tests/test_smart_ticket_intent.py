"""Automated tests for Smart Ticket Recommendation, Ticket Intent, and Response Engine (8 cases)."""

import sys
from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.database import Base, get_db
from app.main import app
from app.ml.prediction_engine import EVPredictionEngine

engine = EVPredictionEngine()
engine.load_models()


def test_1_general_ev_question_no_ticket():
    res = engine.predict("What is the difference between Eco and Sport mode torque?")
    assert res.ticket_intent == "general_enquiry"
    assert res.ticket_recommendation is False
    assert res.requires_confirmation is False


def test_2_battery_range_question_normal_answer():
    res = engine.predict("Battery health report shows 86% after two years, is this normal?")
    assert res.ticket_intent == "general_enquiry"
    assert res.ticket_recommendation is False
    assert res.requires_confirmation is False
    assert "85–92%" in res.suggested_response or "battery" in res.suggested_response.lower()


def test_3_simple_charging_problem_troubleshooting_first():
    res = engine.predict("Home wallbox charger trips the MCB when I plug in.")
    assert res.predicted_category == "Charging Issues"
    assert res.ticket_intent == "troubleshooting"
    assert res.ticket_recommendation is False
    assert res.requires_confirmation is False


def test_4_serious_unresolved_battery_problem_suggests_ticket():
    res = engine.predict("My EV battery drains fast and I already tried everything, still not working.")
    assert res.ticket_intent == "unresolved_issue"
    assert res.ticket_recommendation is True
    assert res.requires_confirmation is True


def test_5_explicit_complaint_offers_ticket():
    res = engine.predict("I want to raise a complaint about my charging billing.")
    assert res.ticket_intent == "ticket_creation_request"
    assert res.ticket_recommendation is True
    assert res.requires_confirmation is True


def test_6_customer_declines_ticket_not_repeated(tmp_path):
    db_file = tmp_path / "test_decline.db"
    test_engine = create_engine(f"sqlite:///{db_file.as_posix()}", connect_args={"check_same_thread": False})
    TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        s = TestingSession()
        try:
            yield s
        finally:
            s.close()

    app.dependency_overrides[get_db] = override_get_db
    try:
        with TestClient(app) as c:
            reg = c.post(
                "/api/auth/register",
                json={"full_name": "Test User", "email": "decline@example.com", "password": "Password123"},
            )
            headers = {"Authorization": f"Bearer {reg.json()['access_token']}"}

            # 1. Unresolved issue -> suggests ticket
            r1 = c.post("/api/chat", json={"message": "Battery issue persists and tried everything."}, headers=headers).json()
            assert r1["ticket_recommendation"] is True
            cid = r1["conversation_id"]

            # 2. Customer declines
            r2 = c.post("/api/chat", json={"message": "No, not now", "conversation_id": cid}, headers=headers).json()
            assert r2["ticket_intent"] == "decline_ticket"
            assert r2["ticket_recommendation"] is False

            # 3. Follow-up unresolved issue in same conversation -> respects decline
            r3 = c.post("/api/chat", json={"message": "Still not working after restart.", "conversation_id": cid}, headers=headers).json()
            assert r3["ticket_recommendation"] is False
    finally:
        app.dependency_overrides.clear()


def test_7_ticket_status_enquiry_provides_tracking_guidance():
    res = engine.predict("How can I check my ticket status?")
    assert res.ticket_intent == "ticket_status_enquiry"
    assert res.ticket_recommendation is False
    assert "Support Tickets" in res.suggested_response


def test_8_emergency_safety_issue_provides_immediate_safety_instructions():
    res = engine.predict("There is smoke and burning smell coming from the EV battery!")
    assert res.ticket_intent == "emergency"
    assert res.ticket_recommendation is True
    assert res.requires_confirmation is True
    assert "EMERGENCY SAFETY NOTICE" in res.suggested_response
