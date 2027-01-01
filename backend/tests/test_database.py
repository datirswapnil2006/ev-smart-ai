"""Database schema initialization and ORM CRUD tests (no dummy seed data)."""

import sys
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.db_init import init_database
from app.models import Conversation, Message, SupportTicket, TicketCategory, User
from app.utils.security import hash_password


def test_database_schema_and_crud(tmp_path):
    db_file = tmp_path / "test_sql_crud.db"
    test_engine = create_engine(f"sqlite:///{db_file.as_posix()}", connect_args={"check_same_thread": False})
    TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

    tables = init_database(custom_engine=test_engine, custom_session_factory=TestingSession)
    assert "users" in tables
    assert "support_tickets" in tables
    assert "conversations" in tables

    db = TestingSession()
    try:
        assert db.query(TicketCategory).count() == 6

        user = User(
            full_name="Test User",
            email="user@evsmartai.com",
            password_hash=hash_password("Pass@123"),
            role="customer",
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        conv = Conversation(user_id=user.id, title="Charging check", language="English")
        db.add(conv)
        db.flush()

        msg = Message(conversation_id=conv.id, sender="customer", original_text="EV not charging", language="English")
        db.add(msg)

        ticket = SupportTicket(
            ticket_code="EV-SQL-001",
            user_id=user.id,
            conversation_id=conv.id,
            subject="EV not charging",
            description="EV not charging at home wallbox",
            category="Charging Issues",
            priority="High",
            sentiment="Negative",
            language="English",
            status="Open",
            confidence=0.85,
        )
        db.add(ticket)
        db.commit()

        assert db.query(SupportTicket).count() == 1
        db.delete(conv)
        db.commit()
        assert db.query(Message).count() == 0
    finally:
        db.close()
