import hashlib
import hmac
import secrets
from decimal import Decimal
from app.config.app_config import settings


def generate_token():
    return secrets.token_urlsafe(32)

def hash_token(token: str) -> str:
    key = settings.RESET_TOKEN_SECRET_KEY
    if isinstance(key, str):
        key = key.encode("utf-8")
    return hmac.new(key, token.encode("utf-8"), hashlib.sha256).hexdigest()

def decimal_to_float(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError
