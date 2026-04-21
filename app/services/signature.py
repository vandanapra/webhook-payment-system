import hmac
import hashlib

SECRET = "test_secret"

def verify_signature(secret: str, body: bytes, signature: str) -> bool:
    generated = hmac.new(
        secret.encode(),
        body,
        hashlib.sha256
    ).hexdigest()
    return generated == signature