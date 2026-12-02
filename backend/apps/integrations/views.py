import math

from django.conf import settings
from django.core.cache import cache
from django.http import JsonResponse
from django.views.decorators.http import require_GET

from apps.integrations.models import GitHubCommit
from apps.integrations.services import (
    TIMELINE_CACHE_KEY,
    TIMELINE_CACHE_TTL,
    fetch_github_contributions,
    fetch_weather_payload,
)


@require_GET
def weather_view(request):
    try:
        lat = float(request.GET.get("lat", ""))
        lon = float(request.GET.get("lon", ""))
    except (TypeError, ValueError):
        return JsonResponse({"ok": False, "error": "Invalid lat/lon"}, status=400)

    if (
        not math.isfinite(lat)
        or not math.isfinite(lon)
        or abs(lat) > 90
        or abs(lon) > 180
    ):
        return JsonResponse({"ok": False, "error": "Invalid lat/lon"}, status=400)

    try:
        payload = fetch_weather_payload(lat, lon)
        return JsonResponse({"ok": True, **payload})
    except Exception as exc:  # noqa: BLE001
        return JsonResponse({"ok": False, "error": str(exc)})


@require_GET
def contributions_view(request):
    username = getattr(settings, "GITHUB_USERNAME", "").strip()
    token = getattr(settings, "GITHUB_TOKEN", "")
    if not username:
        return JsonResponse({"username": "", "weeks": []})
    try:
        weeks = fetch_github_contributions(username, token)
        return JsonResponse({"username": username, "weeks": weeks})
    except Exception:  # noqa: BLE001
        return JsonResponse({"username": username, "weeks": []})


@require_GET
def commits_timeline_view(request):
    cached = cache.get(TIMELINE_CACHE_KEY)
    if cached is not None:
        return JsonResponse(cached, safe=False)

    commits = GitHubCommit.objects.order_by("-commit_date")[:3000]
    payload = [
        {
            "commitDate": c.commit_date.isoformat(),
            "message": c.message,
            "repoName": c.repo_name,
            "url": c.url,
        }
        for c in commits
    ]
    cache.set(TIMELINE_CACHE_KEY, payload, timeout=TIMELINE_CACHE_TTL)
    return JsonResponse(payload, safe=False)
