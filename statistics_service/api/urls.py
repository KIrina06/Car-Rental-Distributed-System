from django.urls import path
from .views import health, statistics_report

urlpatterns = [
    path("manage/health", health),
    path("api/v1/statistics", statistics_report),
]