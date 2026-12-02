from __future__ import annotations

import logging
from urllib.parse import urlencode

from allauth.account.adapter import DefaultAccountAdapter
from allauth.core.exceptions import ImmediateHttpResponse
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import transaction
from django.http import HttpRequest, HttpResponseRedirect

logger = logging.getLogger(__name__)

SENSITIVE_EXTRA_DATA_KEYS = frozenset(
    {"api_key", "access_token", "refresh_token", "id_token", "secret", "password"}
)


def sanitize_extra_data(data: dict | None) -> dict:
    """Strip sensitive credential fields before persisting OAuth extra_data."""
    if not isinstance(data, dict):
        return {}
    return {
        k: v
        for k, v in data.items()
        if str(k).lower() not in SENSITIVE_EXTRA_DATA_KEYS
    }


def _unauthorized_redirect(request: HttpRequest, code: str) -> HttpResponseRedirect:
    query = urlencode({"auth_error": code})
    return HttpResponseRedirect(f"{settings.LOGIN_URL}?{query}")


def _extract_verified_google_email(sociallogin) -> str | None:
    for ea in getattr(sociallogin, "email_addresses", []) or []:
        if ea.verified and ea.email:
            return ea.email.strip().lower()

    extra = getattr(sociallogin.account, "extra_data", None) or {}
    email = str(extra.get("email") or "").strip().lower()
    if email and extra.get("email_verified") is True:
        return email
    return None


def _try_bootstrap_google_owner(request: HttpRequest, sociallogin) -> bool:
    """
    Allow one-time passwordless owner creation when:
    - OWNER_GOOGLE_EMAIL is configured,
    - provider is Google and email is verified & matches OWNER_GOOGLE_EMAIL,
    - no superuser and no Google SocialAccount exist yet.
    """
    target_email = getattr(settings, "OWNER_GOOGLE_EMAIL", "").strip().lower()
    if not target_email:
        return False
    if sociallogin.account.provider != "google":
        return False

    verified_email = _extract_verified_google_email(sociallogin)
    if not verified_email or verified_email != target_email:
        return False

    from allauth.socialaccount.models import SocialAccount

    User = get_user_model()
    with transaction.atomic():
        if User.objects.filter(is_superuser=True).exists():
            return False
        if SocialAccount.objects.filter(provider="google").exists():
            return False

        username = verified_email.split("@", 1)[0][:30] or "owner"
        if User.objects.filter(username=username).exists():
            username = f"{username[:20]}_owner"

        owner = User(
            username=username,
            email=verified_email,
            is_active=True,
            is_staff=True,
            is_superuser=True,
        )
        owner.set_unusable_password()
        sociallogin.user = owner
        sociallogin.save(request, connect=False)
        return True


class OwnerOnlyAccountAdapter(DefaultAccountAdapter):
    """Disable all public registrations while keeping session login working for the owner."""

    def is_open_for_signup(self, request: HttpRequest) -> bool:
        return False


class OwnerOnlySocialAccountAdapter(DefaultSocialAccountAdapter):
    """
    Enforce strict single-owner authentication:
    - Public social signup is permanently disabled.
    - One-time passwordless owner bootstrap is allowed strictly for OWNER_GOOGLE_EMAIL
      before any superuser or Google account exists.
    - All other unbound third-party identities are rejected without creating any user record.
    - Existing bound accounts must belong to an active staff user.
    - Only authenticated staff owners can connect a second OAuth identity.
    """

    def is_open_for_signup(self, request: HttpRequest, sociallogin) -> bool:
        return False

    def is_auto_signup_allowed(self, request: HttpRequest, sociallogin) -> bool:
        return False

    def can_authenticate_by_email(self, sociallogin, email) -> bool:
        return False

    def pre_social_login(self, request: HttpRequest, sociallogin) -> None:
        if sociallogin.account and isinstance(sociallogin.account.extra_data, dict):
            sociallogin.account.extra_data = sanitize_extra_data(
                sociallogin.account.extra_data
            )

        # Already-signed-in owner connecting another OAuth identity
        if request.user.is_authenticated:
            if not (request.user.is_active and request.user.is_staff):
                raise ImmediateHttpResponse(
                    _unauthorized_redirect(request, "forbidden")
                )
            return

        # First-time passwordless owner bootstrap via pre-authorized Google email
        if not sociallogin.is_existing and _try_bootstrap_google_owner(request, sociallogin):
            return

        # Login attempt from an unauthenticated browser:
        # Must already be bound to an existing active staff user.
        if not sociallogin.is_existing:
            raise ImmediateHttpResponse(
                _unauthorized_redirect(request, "unregistered_owner")
            )

        user = sociallogin.user
        if not (user and user.is_active and user.is_staff):
            raise ImmediateHttpResponse(
                _unauthorized_redirect(request, "not_staff")
            )

    def save_user(self, request: HttpRequest, sociallogin, form=None):
        raise ImmediateHttpResponse(
            _unauthorized_redirect(request, "signup_disabled")
        )

    def on_authentication_error(
        self,
        request: HttpRequest,
        provider,
        error=None,
        exception=None,
        extra_context=None,
    ) -> None:
        logger.error(
            "Social auth error provider=%s error=%s exc=%r host=%s",
            getattr(provider, "id", provider),
            error,
            exception,
            request.get_host(),
        )
