import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.hashers import check_password, make_password

from .jwt_utils import ISSUER, AUDIENCE, create_access_token, get_jwks
from .models import User
from datetime import timedelta
from urllib.parse import urlencode

from django.shortcuts import render, redirect
from django.utils import timezone
from .models import User, AuthorizationCode

def health(request):
    return JsonResponse({"status": "OK"}, status=200)


def openid_configuration(request):
    return JsonResponse({
        "issuer": ISSUER,
        "authorization_endpoint": ISSUER + "api/v1/authorize",
        "token_endpoint": ISSUER + "oauth/token",
        "jwks_uri": ISSUER + ".well-known/jwks.json",
        "response_types_supported": ["code"],
        "grant_types_supported": ["authorization_code", "password"],
        "subject_types_supported": ["public"],
        "id_token_signing_alg_values_supported": ["RS256"],
        "scopes_supported": ["openid", "profile", "email"],
        "token_endpoint_auth_methods_supported": ["client_secret_post"]
    })


def jwks(request):
    return JsonResponse(get_jwks(), status=200)


@csrf_exempt
def token(request):
    if request.method != "POST":
        return JsonResponse({"message": "Method not allowed"}, status=405)

    try:
        if request.content_type == "application/json":
            body = json.loads(request.body.decode("utf-8"))
        else:
            body = request.POST
    except Exception:
        return JsonResponse({"message": "Invalid request"}, status=400)

    grant_type = body.get("grant_type")

    if grant_type == "password":
        username = body.get("username")
        password = body.get("password")

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return JsonResponse({"message": "Invalid credentials"}, status=401)

        if not check_password(password, user.password):
            return JsonResponse({"message": "Invalid credentials"}, status=401)

        access_token = create_access_token(user)

        return JsonResponse({
            "access_token": access_token,
            "id_token": access_token,
            "token_type": "Bearer",
            "expires_in": 3600,
            "scope": "openid profile email"
        }, status=200)

    if grant_type == "authorization_code":
        code = body.get("code")
        redirect_uri = body.get("redirect_uri")
        client_id = body.get("client_id")

        try:
            auth_code = AuthorizationCode.objects.get(code=code)
        except AuthorizationCode.DoesNotExist:
            return JsonResponse({"message": "Invalid code"}, status=401)

        if not auth_code.is_valid():
            return JsonResponse({"message": "Invalid code"}, status=401)

        if auth_code.redirect_uri != redirect_uri or auth_code.client_id != client_id:
            return JsonResponse({"message": "Invalid code"}, status=401)

        auth_code.used = True
        auth_code.save()

        access_token = create_access_token(auth_code.user)

        return JsonResponse({
            "access_token": access_token,
            "id_token": access_token,
            "token_type": "Bearer",
            "expires_in": 3600,
            "scope": auth_code.scope
        }, status=200)

    return JsonResponse({"message": "Unsupported grant_type"}, status=400)

@csrf_exempt
def authorize(request):
    if request.method == "GET":
        return render(request, "api/login.html", {
            "client_id": request.GET.get("client_id", ""),
            "redirect_uri": request.GET.get("redirect_uri", ""),
            "scope": request.GET.get("scope", "openid profile email"),
            "state": request.GET.get("state", ""),
        })

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        client_id = request.POST.get("client_id")
        redirect_uri = request.POST.get("redirect_uri")
        scope = request.POST.get("scope")
        state = request.POST.get("state")

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return render(request, "api/login.html", {
                "client_id": client_id,
                "redirect_uri": redirect_uri,
                "scope": scope,
                "state": state,
                "error": "Invalid credentials",
            })

        if not check_password(password, user.password):
            return render(request, "api/login.html", {
                "client_id": client_id,
                "redirect_uri": redirect_uri,
                "scope": scope,
                "state": state,
                "error": "Invalid credentials",
            })

        auth_code = AuthorizationCode.objects.create(
            user=user,
            client_id=client_id,
            redirect_uri=redirect_uri,
            scope=scope,
            expires_at=timezone.now() + timedelta(minutes=5),
        )

        params = {
            "code": str(auth_code.code)
        }


        if state:
            params["state"] = state

        return redirect(redirect_uri + "?" + urlencode(params))

    return JsonResponse({"message": "Method not allowed"}, status=405)

@csrf_exempt
def create_user(request):
    if request.method != "POST":
        return JsonResponse({"message": "Method not allowed"}, status=405)

    role = getattr(request, "jwt_role", "USER")
    if role != "ADMIN":
        return JsonResponse({"message": "Forbidden"}, status=403)

    try:
        body = json.loads(request.body.decode("utf-8"))
    except Exception:
        return JsonResponse({"message": "Invalid JSON"}, status=400)

    username = body.get("username")
    email = body.get("email")
    password = body.get("password")
    first_name = body.get("firstName", "")
    last_name = body.get("lastName", "")
    user_role = body.get("role", "USER")

    if not username or not email or not password:
        return JsonResponse({"message": "username, email and password are required"}, status=400)

    if user_role not in ["USER", "ADMIN"]:
        return JsonResponse({"message": "Invalid role"}, status=400)

    if User.objects.filter(username=username).exists():
        return JsonResponse({"message": "Username already exists"}, status=409)

    if User.objects.filter(email=email).exists():
        return JsonResponse({"message": "Email already exists"}, status=409)

    user = User.objects.create(
        username=username,
        email=email,
        password=make_password(password),
        first_name=first_name,
        last_name=last_name,
        role=user_role,
    )

    return JsonResponse({
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "firstName": user.first_name,
        "lastName": user.last_name,
        "role": user.role,
    }, status=201)