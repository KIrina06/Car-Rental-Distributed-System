from django.urls import path

from .views import (
    health,
    openid_configuration,
    jwks,
    token,
    authorize, create_user,
)


urlpatterns = [
    path("manage/health", health),
    path(".well-known/openid-configuration", openid_configuration),
    path(".well-known/jwks.json", jwks),
    path("oauth/token", token),
    path("api/v1/authorize", authorize),
    path("api/v1/users", create_user),
]