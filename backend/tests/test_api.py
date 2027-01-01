"""Integration tests for FastAPI backend endpoints, guest access, and user isolation."""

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


def _register_and_headers(client: TestClient, email: str, name: str = "User"):
    reg = client.post(
        "/api/auth/register",
        json={
            "full_name": name,
            "email": email,
            "password": "securepassword123",
            "preferred_language": "English",
            "vehicle_model": "EV-X2",
        },
    )
    assert reg.status_code == 201
    return {"Authorization": f"Bearer {reg.json()['access_token']}"}


def test_health_endpoint(client: TestClient):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert data["database"] == "ok"
    assert data["models_loaded"] is True
    assert len(data["supported_languages"]) == 12


def test_guest_access_and_protected_module_enforcement(client: TestClient):
    # Guest can use AI Support Chat (temporary, not persisted)
    guest_chat = client.post(
        "/api/chat",
        json={"message": "My EV is not charging even after connecting the CCS2 charger."},
    )
    assert guest_chat.status_code == 200
    gc = guest_chat.json()
    assert gc["predicted_category"] == "Charging"
    assert gc["conversation_id"] == 0

    # Guest cannot access protected endpoints
    assert client.get("/api/conversations").status_code == 401
    assert client.get("/api/tickets").status_code == 401
    assert client.post("/api/tickets", json={"subject": "Test", "description": "Test desc"}).status_code == 401
    assert client.get("/api/analytics/summary").status_code == 401


def test_auth_register_login_me_and_change_password(client: TestClient):
    headers = _register_and_headers(client, "aarav@example.com", "Aarav Sharma")

    login = client.post(
        "/api/auth/login",
        json={"email": "aarav@example.com", "password": "securepassword123"},
    )
    assert login.status_code == 200

    me = client.get("/api/auth/me", headers=headers)
    assert me.status_code == 200
    assert me.json()["full_name"] == "Aarav Sharma"

    bad_pw = client.post(
        "/api/auth/change-password",
        json={"current_password": "wrongpassword", "new_password": "newsecurepassword"},
        headers=headers,
    )
    assert bad_pw.status_code == 400

    good_pw = client.post(
        "/api/auth/change-password",
        json={"current_password": "securepassword123", "new_password": "newsecurepassword"},
        headers=headers,
    )
    assert good_pw.status_code == 200

    new_login = client.post(
        "/api/auth/login",
        json={"email": "aarav@example.com", "password": "newsecurepassword"},
    )
    assert new_login.status_code == 200


def test_authenticated_chat_tickets_and_user_isolation(client: TestClient):
    h1 = _register_and_headers(client, "cust1@example.com", "Customer One")
    h2 = _register_and_headers(client, "cust2@example.com", "Customer Two")

    # Customer 1 chats -> persisted
    chat1 = client.post(
        "/api/chat",
        json={"message": "My EV is not charging even after connecting the CCS2 charger."},
        headers=h1,
    )
    assert chat1.status_code == 200
    conv_id = chat1.json()["conversation_id"]
    assert conv_id > 0

    # Customer 2 cannot read Customer 1's conversation
    assert client.get(f"/api/conversations/{conv_id}", headers=h2).status_code == 403
    assert len(client.get("/api/conversations", headers=h2).json()) == 0

    # Customer 1 previews ML prediction, corrects category, and creates a ticket
    preview = client.post(
        "/api/tickets/predict",
        json={
            "subject": "EV not charging at home",
            "description": "Home wallbox charger trips the MCB every time I plug in.",
        },
        headers=h1,
    )
    assert preview.status_code == 200
    assert preview.json()["predicted_category"] == "Charging"

    create = client.post(
        "/api/tickets",
        json={
            "subject": "EV not charging at home",
            "description": "Home wallbox charger trips the MCB every time I plug in.",
            "category": "Something else",  # Customer category correction
            "conversation_id": conv_id,
        },
        headers=h1,
    )
    assert create.status_code == 201
    assert create.json()["category"] == "Something else"
    tid = create.json()["id"]

    # Customer 2 cannot view Customer 1's ticket
    assert client.get(f"/api/tickets/{tid}", headers=h2).status_code == 403
    assert client.get("/api/tickets", headers=h2).json()["total"] == 0

    # Customer 1 sees their own ticket & analytics
    assert client.get("/api/tickets", headers=h1).json()["total"] == 1
    assert client.get("/api/analytics/summary", headers=h1).json()["total_tickets"] == 1
    assert client.get("/api/analytics/summary", headers=h2).json()["total_tickets"] == 0
