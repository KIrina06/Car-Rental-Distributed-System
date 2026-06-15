import json
import time
import uuid
import os
import jwt
from cryptography.hazmat.primitives.asymmetric import rsa
from jwt.algorithms import RSAAlgorithm


ISSUER = os.getenv("OIDC_ISSUER", "http://localhost:8090/")
AUDIENCE = "car-rental-api"
KEY_ID = "car-rental-key-1"

PRIVATE_KEY = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

PUBLIC_KEY = PRIVATE_KEY.public_key()


def get_jwks():
    jwk = json.loads(RSAAlgorithm.to_jwk(PUBLIC_KEY))
    jwk["kid"] = KEY_ID
    jwk["use"] = "sig"
    jwk["alg"] = "RS256"

    return {
        "keys": [jwk]
    }


def create_access_token(user):
    now = int(time.time())

    payload = {
        "iss": ISSUER,
        "sub": str(user.id),
        "aud": AUDIENCE,
        "iat": now,
        "exp": now + 3600,
        "scope": "openid profile email",
        "username": user.username,
        "email": user.email,
        "firstName": user.first_name,
        "lastName": user.last_name,
        "role": user.role,
        "jti": str(uuid.uuid4()),
    }

    return jwt.encode(
        payload,
        PRIVATE_KEY,
        algorithm="RS256",
        headers={"kid": KEY_ID}
    )