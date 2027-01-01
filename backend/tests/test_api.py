"""Phase 5 integration tests for FastAPI backend endpoints."""

import sys
from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.database import Base, get_db
from app.main import app


@pytest.fixture()
def client(tmp_path):
    db_file = tmp_path / "test_ev_smart_ai.db"
    test_engine = create_engine(f"sqlite:///{db_file.as_posix()}", connect_args={"check_same_thread": False})
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_health_endpoint(client: TestClient):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert data["database"] == "ok"
    assert data["models_loaded"] is True
    assert len(data["supported_languages"]) == 12


def test_auth_register_login_and_me(client: TestClient):
    reg = client.post(
        "/api/auth/register",
        json={
            "full_name": "Aarav Sharma",
            "email": "aarav@example.com",
            "password": "securepassword123",
            "preferred_language": "Hindi",
            "vehicle_model": "EV-X2",
        },
    )
    assert reg.status_code == 201
    token = reg.json()["access_token"]
    assert reg.json()["user"]["email"] == "aarav@example.com"

    login = client.post(
        "/api/auth/login",
        json={"email": "aarav@example.com", "password": "securepassword123"},
    )
    assert login.status_code == 200

    me = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["full_name"] == "Aarav Sharma"


def test_chat_and_conversations_flow(client: TestClient):
    chat1 = client.post(
        "/api/chat",
        json={"message": "My EV is not charging even after connecting the CCS2 charger."},
    )
    assert chat1.status_code == 200
    d1 = chat1.json()
    assert d1["predicted_category"] == "Charging Issues"
    assert d1["detected_language"] == "English"
    assert d1["confidence"]["category"] > 0.5
    conv_id = d1["conversation_id"]

    # Follow-up in Hindi in the same conversation
    chat2 = client.post(
        "/api/chat",
        json={
            "message": "चार्जर लगाने के बाद भी मेरी इलेक्ट्रिक कार चार्ज नहीं हो रही है।",
            "conversation_id": conv_id,
        },
    )
    assert chat2.status_code == 200
    d2 = chat2.json()
    assert d2["conversation_id"] == conv_id
    assert d2["detected_language"] == "Hindi"

    conv = client.get(f"/api/conversations/{conv_id}")
    assert conv.status_code == 200
    assert len(conv.json()["messages"]) == 4  # 2 customer + 2 AI


def test_tickets_crud_and_analytics(client: TestClient):
    create = client.post(
        "/api/tickets",
        json={
            "subject": "EV not charging at home",
            "description": "Home wallbox charger trips the MCB every time I plug in.",
        },
    )
    assert create.status_code == 201
    t = create.json()
    assert t["category"] == "Charging Issues"
    assert t["status"] == "Open"
    tid = t["id"]

    listing = client.get("/api/tickets?category=Charging%20Issues")
    assert listing.status_code == 200
    assert listing.json()["total"] == 1

    detail = client.get(f"/api/tickets/{tid}")
    assert detail.status_code == 200
    assert detail.json()["ticket_code"] == t["ticket_code"]

    patch = client.patch(
        f"/api/tickets/{tid}",
        json={"status": "Resolved", "admin_notes": "Replaced faulty MCB."},
    )
    assert patch.status_code == 200
    assert patch.json()["status"] == "Resolved"

    analytics = client.get("/api/analytics/summary")
    assert analytics.status_code == 200
    assert analytics.json()["total_tickets"] == 1
    assert analytics.json()["resolved_tickets"] == 1

    missing = client.get("/api/tickets/99999")
    assert missing.status_code == 404
