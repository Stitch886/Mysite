from allauth.socialaccount.models import SocialAccount
from django.conf import settings
from django.db.models import Sum

from apps.articles.models import Article, ArticleView
from apps.signals.models import Signal


def oauth_settings(request):
    providers = getattr(settings, "SOCIALACCOUNT_PROVIDERS", {})
    google_cfg = providers.get("google", {})
    linuxdo_cfg = providers.get("linuxdo", {})
    data = {
        "is_debug": getattr(settings, "DEBUG", False),
        "allow_dev_password_login": getattr(settings, "ALLOW_DEV_PASSWORD_LOGIN", False),
        "google_oauth_configured": bool(google_cfg.get("APPS")),
        "linuxdo_oauth_configured": bool(linuxdo_cfg.get("APPS")),
    }

    user = getattr(request, "user", None)
    if (
        request.path.startswith("/admin/")
        and user is not None
        and user.is_authenticated
        and user.is_staff
    ):
        total_views = ArticleView.objects.aggregate(total=Sum("views")).get("total") or 0
        data["admin_stats"] = {
            "published_articles": Article.objects.filter(status=Article.Status.PUBLISHED).count(),
            "draft_articles": Article.objects.filter(status=Article.Status.DRAFT).count(),
            "total_views": total_views,
            "pending_signals": Signal.objects.filter(status=Signal.Status.PENDING).count(),
            "approved_signals": Signal.objects.filter(status=Signal.Status.APPROVED).count(),
            "social_count": SocialAccount.objects.filter(user=user).count(),
        }
    return data
