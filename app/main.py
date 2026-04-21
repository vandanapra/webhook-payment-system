from fastapi import FastAPI, Request, HTTPException, Depends
from sqlalchemy.orm import Session
from app.db.database import SessionLocal, engine, Base
from app.models.payment_event import PaymentEvent
from app.services.signature import verify_signature, SECRET

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# =============================
# POST /webhook/payments
# =============================
@app.post("/webhook/payments")
async def webhook(request: Request, db: Session = Depends(get_db)):
    raw_body = await request.body()

    signature = request.headers.get("X-Razorpay-Signature")

    if not signature:
        raise HTTPException(status_code=403, detail="Missing signature")

    if not verify_signature(SECRET, raw_body, signature):
        raise HTTPException(status_code=403, detail="Invalid signature")

    try:
        data = await request.json()
    except:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    try:
        event_id = data["id"]
        event_type = data["event"]
        payment_id = data["payload"]["payment"]["entity"]["id"]
    except KeyError:
        raise HTTPException(status_code=400, detail="Invalid payload structure")

    # Idempotency check
    existing = db.query(PaymentEvent).filter_by(event_id=event_id).first()
    if existing:
        return {"message": "Duplicate event ignored"}

    event = PaymentEvent(
        event_id=event_id,
        payment_id=payment_id,
        event_type=event_type,
        payload=data
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return {"status": "success"}


# =============================
# GET /payments/{payment_id}/events
# =============================
@app.get("/payments/{payment_id}/events")
def get_events(payment_id: str, db: Session = Depends(get_db)):
    events = db.query(PaymentEvent)\
        .filter_by(payment_id=payment_id)\
        .order_by(PaymentEvent.received_at)\
        .all()

    return [
        {
            "event_type": e.event_type,
            "received_at": e.received_at
        }
        for e in events
    ]