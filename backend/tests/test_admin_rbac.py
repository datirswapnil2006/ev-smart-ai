"""Phase 9 RBAC and Admin Dashboard API tests."""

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
from app.utils.security import create_access_token, hash_password


@pytest.fixture()
def rbac_client(tmp_path):
    db_file = tmp_path / "test_rbac.db"
    test_engine = create_engine(f"sqlite:///{db_file.as_posix()}", connect_args={"check_same_thread": False})
    TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    db = TestingSession()
    cust = User(
        full_name="Customer One",
        email="cust@example.com",
        password_hash=hash_password("Pass@123"),
        role="customer",
    )
    admin = User(
        full_name="Admin One",
        email="admin@example.com",
        password_hash=hash_password("Admin@123"),
        role="admin",
    )
    db.add_all([cust, admin])
    db.commit()
    db.refresh(cust)
    db.refresh(admin)

    cust_token = create_access_token(cust.id, cust.email, cust.role)
    admin_token = create_access_token(admin.id, admin.email, admin.role)
    db.close()

    def override_get_db():
        s = TestingSession()
        try:
            yield s
        finally:
            s.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c, cust_token, admin_token
    app.dependency_overrides.clear()


def test_admin_endpoints_enforce_rbac(rbac_client):
    client, cust_token, admin_token = rbac_client

    # Create a ticket as customer first
    t_resp = client.post(
        "/api/tickets",
        json={"subject": "Motor noise", "description": "Motor makes whining noise above 60 km/h."},
        headers={"Authorization": f"Bearer {cust_token}"},
    )
    tid = t_resp.json()["id"]

    # Unauthenticated -> 401
    assert client.get("/api/analytics/admin-summary").status_code == 401
    assert client.patch(f"/api/tickets/{tid}/admin", json={"status": "Resolved"}).status_code == 401

    # Customer -> 403
    assert client.get("/api/analytics/admin-summary", headers={"Authorization": f"Bearer {cust_token}"}).status_code == 403
    assert (
        client.patch(
            f"/api/tickets/{tid}/admin",
            json={"status": "Resolved"},
            headers={"Authorization": f"Bearer {cust_token}"},
        ).status_code
        == 403
    )

    # Admin -> 200
    summary = client.get("/api/analytics/admin-summary", headers={"Authorization": f"Bearer {admin_token}"})
    assert summary.status_code == 200
    assert summary.json()["total_tickets"] == 1
    assert len(summary.json()["ticket_trends"]) >= 1

    patched = client.patch(
        f"/api/tickets/{tid}/admin",
        json={"status": "Resolved"},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert patched.status_code == 200
    assert patched.json()["status"] == "Resolved"
