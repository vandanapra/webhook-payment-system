from sqlalchemy import Column, Integer, String, DateTime, JSON
from datetime import datetime
from db.database import Base

class PaymentEvent(Base):
    __tablename__ = "payment_events"

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(String, unique=True, index=True)
    payment_id = Column(String, index=True)
    event_type = Column(String)
    payload = Column(JSON)
    received_at = Column(DateTime, default=datetime.utcnow)