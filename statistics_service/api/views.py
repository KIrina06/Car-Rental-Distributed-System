from django.db.models import Count, Sum
from django.http import JsonResponse

from .models import ActionEvent


def health(request):
    return JsonResponse({"status": "OK"}, status=200)


def statistics_report(request):
    role = getattr(request, "jwt_role", "USER")

    if role != "ADMIN":
        return JsonResponse({"message": "Forbidden"}, status=403)

    total_events = ActionEvent.objects.count()

    by_type = list(
        ActionEvent.objects
        .values("event_type")
        .annotate(count=Count("id"))
        .order_by("event_type")
    )

    total_income = ActionEvent.objects.filter(
        event_type="RENT_CREATED"
    ).aggregate(total=Sum("price"))["total"] or 0

    return JsonResponse({
        "totalEvents": total_events,
        "totalIncome": total_income,
        "eventsByType": by_type,
    }, status=200)