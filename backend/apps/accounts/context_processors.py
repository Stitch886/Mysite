from django.conf import settings


def oauth_settings(request):
    providers = getattr(settings, "SOCIALACCOUNT_PROVIDERS", {})
    google_cfg = providers.get("google", {})
    linuxdo_cfg = providers.get("linuxdo", {})
    return {
        "is_debug": getattr(settings, "DEBUG", False),
        "allow_dev_password_login": getattr(settings, "ALLOW_DEV_PASSWORD_LOGIN", False),
        "google_oauth_configured": bool(google_cfg.get("APPS")),
        "linuxdo_oauth_configured": bool(linuxdo_cfg.get("APPS")),
    }
