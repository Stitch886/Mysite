from allauth.socialaccount.models import SocialAccount
from django.conf import settings
from django.contrib.auth import logout
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_POST


@ensure_csrf_cookie
@require_GET
def auth_me(request):
    user = request.user
    providers = getattr(settings, "SOCIALACCOUNT_PROVIDERS", {})
    google_enabled = bool(providers.get("google", {}).get("APPS"))
    linuxdo_enabled = bool(providers.get("linuxdo", {}).get("APPS"))

    if not user.is_authenticated or not (user.is_active and user.is_staff):
        return JsonResponse(
            {
                "authenticated": False,
                "isStaff": False,
                "username": None,
                "connectedProviders": [],
                "googleEnabled": google_enabled,
                "linuxdoEnabled": linuxdo_enabled,
            }
        )

    connected = list(
        SocialAccount.objects.filter(user=user).values_list("provider", flat=True)
    )
    return JsonResponse(
        {
            "authenticated": True,
            "isStaff": True,
            "username": user.username,
            "connectedProviders": connected,
            "googleEnabled": google_enabled,
            "linuxdoEnabled": linuxdo_enabled,
        }
    )


@require_POST
def auth_logout(request):
    logout(request)
    return JsonResponse({"success": True})
