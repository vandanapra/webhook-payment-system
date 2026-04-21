# Webhook Payment System

## Setup
pip install -r requirements.txt

## Run
uvicorn main:app --reload

## Endpoints

POST /webhook/payments  
GET /payments/{payment_id}/events

## Testing
Use curl commands provided in code