import json
import os
import time
import urllib.request

import jwt
from django.http import JsonResponse
from jwt.algorithms import RSAAlgorithm


OIDC_ISSUER = os.getenv("OIDC_ISSUER", "http://auth-service:8090/")
OIDC_AUDIENCE = os.getenv("OIDC_AUDIENCE", "car-rental-api")
OIDC_JWKS_URI = os.getenv("OIDC_JWKS_URI", "http://localhost:8090/.well-known/jwks.json")

_jwks_cache = None
_jwks_cache_time = 0


def get_jwks():
    global _jwks_cache, _jwks_cache_time
    now = time.time()

    if _jwks_cache and now - _jwks_cache_time < 3600:
        return _jwks_cache

    with urllib.request.urlopen(OIDC_JWKS_URI, timeout=5) as response:
        _jwks_cache = json.loads(response.read().decode("utf-8"))
        _jwks_cache_time = now
        return _jwks_cache


def get_token_from_header(request):
    auth_header = request.headers.get("Authorization")
    if not auth_header:
        return None

    parts = auth_header.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return None

    return parts[1]


def validate_token(token):
    unverified_header = jwt.get_unverified_header(token)
    kid = unverified_header.get("kid")
    jwks = get_jwks()

    rsa_key = None
    for key in jwks["keys"]:
        if key["kid"] == kid:
            rsa_key = RSAAlgorithm.from_jwk(json.dumps(key))
            break

    if rsa_key is None:
        raise Exception("Unable to find appropriate key")

    return jwt.decode(
        token,
        rsa_key,
        algorithms=["RS256"],
        audience=OIDC_AUDIENCE,
        issuer=OIDC_ISSUER,
    )


class JwtAuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path

        public_paths = [
            "/manage/health",
            "/.well-known/openid-configuration",
            "/.well-known/jwks.json",
            "/oauth/token",
            "/api/v1/authorize",
            "/api/v1/callback",
        ]

        if path in public_paths:
            return self.get_response(request)

        if not path.startswith("/api/"):
            return self.get_response(request)

        token = get_token_from_header(request)
        if not token:
            return JsonResponse({"message": "Unauthorized"}, status=401)

        try:
            payload = validate_token(token)
        except Exception as e:
            print("JWT validation error:", str(e))
            return JsonResponse({"message": "Unauthorized"}, status=401)

        request.jwt_payload = payload
        request.jwt_user = payload.get("email") or payload.get("username") or payload.get("sub")
        request.jwt_role = payload.get("role", "USER")

        return self.get_response(request)