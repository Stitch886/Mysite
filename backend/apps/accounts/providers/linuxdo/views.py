from __future__ import annotations

from allauth.socialaccount.adapter import get_adapter
from allauth.socialaccount.providers.oauth2.views import (
    OAuth2Adapter,
    OAuth2CallbackView,
    OAuth2LoginView,
)
from django.conf import settings
from django.http import HttpRequest


class LinuxDoOAuth2Adapter(OAuth2Adapter):
    provider_id = "linuxdo"

    def _provider_cfg(self) -> dict:
        return getattr(settings, "SOCIALACCOUNT_PROVIDERS", {}).get(self.provider_id, {})

    @property
    def authorize_url(self) -> str:
        return self._provider_cfg().get(
            "AUTHORIZE_URL", "https://connect.linux.do/oauth2/authorize"
        )

    @property
    def access_token_url(self) -> str:
        return self._provider_cfg().get(
            "TOKEN_URL", "https://connect.linux.do/oauth2/token"
        )

    @property
    def profile_url(self) -> str:
        return self._provider_cfg().get(
            "USERINFO_URL", "https://connect.linux.do/api/user"
        )

    def complete_login(self, request: HttpRequest, app, token, **kwargs):
        headers = {"Authorization": f"Bearer {token.token}"}
        with get_adapter().get_requests_session() as sess:
            resp = sess.get(self.profile_url, headers=headers, timeout=10)
            resp.raise_for_status()
            profile_data = resp.json()
        return self.get_provider().sociallogin_from_response(request, profile_data)


oauth2_login = OAuth2LoginView.adapter_view(LinuxDoOAuth2Adapter)
oauth2_callback = OAuth2CallbackView.adapter_view(LinuxDoOAuth2Adapter)
