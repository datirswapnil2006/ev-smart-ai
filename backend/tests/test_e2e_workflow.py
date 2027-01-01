"""Phase 10 end-to-end acceptance workflow test (Customer -> ML Chat -> Ticket -> Admin)."""

import sys
from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.database import Base, get_db
from app.main import app
from app.models import User
from app.utils.security import hash_password


@pytest.fixture()
def e2e_client(tmp_path):
    db_file = tmp_path / "test_e2e.db"
    test_engine = create_engine(f"sqlite:///{db_file.as_posix()}", connect_args={"check_same_thread": False})
    TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    db = TestingSession()
    admin = User(
        full_name="E2E Admin",
        email="e2e_admin@evsmartai.com",
        password_hash=hash_password("Admin@123"),
        role="admin",
    )
    db.add(admin)
    db.commit()
    db.close()

    def override_get_db():
        s = TestingSession()
        try:
            yield s
        finally:
            s.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_complete_customer_and_admin_lifecycle(e2e_client: TestClient):
    # 1. Customer registers & logs in
    reg = e2e_client.post(
        "/api/auth/register",
        json={
            "full_name": "Priya Nair",
            "email": "priya@evsmartai.com",
            "password": "Password123!",
            "preferred_language": "Malayalam",
            "vehicle_model": "EV-X2",
        },
    )
    assert reg.status_code == 201
    cust_token = reg.json()["access_token"]
    cust_headers = {"Authorization": f"Bearer {cust_token}"}

    # 2. Customer sends EV charging issue with preferred Malayalam response language
    chat = e2e_client.post(
        "/api/chat",
        json={
            "message": "RFID card not recognised at public DC fast charger and EV not charging.",
            "preferred_language": "Malayalam",
        },
        headers=cust_headers,
    )
    assert chat.status_code == 200
    c_data = chat.json()
    assert c_data["predicted_category"] == "Charging Issues"
    assert c_data["detected_language"] == "English"
    assert c_data["response_language"] == "Malayalam"
    conv_id = c_data["conversation_id"]

    # 3. Customer creates support ticket from chat
    ticket = e2e_client.post(
        "/api/tickets",
        json={
            "subject": "EV not charging",
            "description": c_data["original_message"],
            "category": c_data["predicted_category"],
            "priority": c_data["predicted_priority"],
            "sentiment": c_data["sentiment"],
            "language": c_data["detected_language"],
            "confidence": c_data["confidence"]["overall"],
            "conversation_id": conv_id,
        },
        headers=cust_headers,
    )
    assert ticket.status_code == 201
    tid = ticket.json()["id"]

    # 4. Customer views conversation history & ticket status
    convs = e2e_client.get("/api/conversations", headers=cust_headers)
    assert convs.status_code == 200
    assert len(convs.json()) == 1

    # 5. Admin logs in, views analytics, and resolves the ticket
    admin_login = e2e_client.post(
        "/api/auth/login",
        json={"email": "e2e_admin@evsmartai.com", "password": "Admin@123"},
    )
    assert admin_login.status_code == 200
    admin_headers = {"Authorization": f"Bearer {admin_login.json()['access_token']}"}

    resolved = e2e_client.patch(
        f"/api/tickets/{tid}/admin",
        json={"status": "Resolved", "admin_notes": "Checked onboard charger."},
        headers=admin_headers,
    )
    assert resolved.status_code == 200
    assert resolved.json()["status"] == "Resolved"

    admin_analytics = e2e_client.get("/api/analytics/admin-summary", headers=admin_headers)
    assert admin_analytics.status_code == 200
    assert admin_analytics.json()["resolved_tickets"] == 1
    assert admin_analytics.json()["model_metadata"] is not None
