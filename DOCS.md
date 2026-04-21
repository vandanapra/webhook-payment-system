## POST /webhook/payments

Headers:
- X-Razorpay-Signature

Body:
- JSON payload

Responses:
- 200 Success
- 403 Invalid Signature
- 400 Bad Request

---

## GET /payments/{payment_id}/events

Response:
[
  {
    "event_type": "payment_authorized",
    "received_at": "timestamp"
  }
]