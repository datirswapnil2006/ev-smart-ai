"""Database initialization and lightweight migration helper."""

from __future__ import annotations

import logging
from sqlalchemy import inspect

from app.database import Base, SessionLocal, engine
from app.models import TicketCategory

logger = logging.getLogger("ev_smart_ai.db_init")

DEFAULT_CATEGORIES = [
    ("Battery Issues", "Traction battery drain, thermal alerts, BMS faults, SOC drops", 12),
    ("Charging Issues", "Wallbox, DC fast charging, onboard charger, port latch issues", 12),
    ("Payment and Billing", "Wallet debits, GST invoices, UPI mandates, refunds", 24),
    ("Software and Application Issues", "Mobile app crashes, OTA updates, digital key, sync", 24),
    ("Vehicle Performance", "Limp mode, regen braking, motor noise, steering/drivetrain", 8),
    ("Service and Maintenance", "Periodic inspections, warranty, workshop updates", 48),
]


def init_database(custom_engine=None, custom_session_factory=None) -> list[str]:
    """Create all missing tables and seed default EV ticket categories."""
    target_engine = custom_engine or engine
    target_session_factory = custom_session_factory or SessionLocal

    Base.metadata.create_all(bind=target_engine)
    inspector = inspect(target_engine)
    tables = inspector.get_table_names()

    db = target_session_factory()
    try:
        if db.query(TicketCategory).count() == 0:
            for name, desc, sla in DEFAULT_CATEGORIES:
                db.add(TicketCategory(name=name, description=desc, sla_hours=sla))
            db.commit()
    finally:
        db.close()

    logger.info("Initialized database tables: %s", tables)
    return tables


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    created = init_database()
    print("Database initialized. Tables:", created)
