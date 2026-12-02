from __future__ import annotations

from allauth.socialaccount.providers.base import ProviderAccount
from allauth.socialaccount.providers.oauth2.provider import OAuth2Provider

from apps.accounts.adapters import sanitize_extra_data
from apps.accounts.providers.linuxdo.views import LinuxDoOAuth2Adapter


class LinuxDoAccount(ProviderAccount):
    def get_avatar_url(self):
        return self.account.extra_data.get("avatar_url")

    def to_str(self):
        return (
            self.account.extra_data.get("username")
            or self.account.extra_data.get("name")
            or super().to_str()
        )


class LinuxDoProvider(OAuth2Provider):
    id = "linuxdo"
    name = "LINUX DO"
    account_class = LinuxDoAccount
    oauth2_adapter_class = LinuxDoOAuth2Adapter

    def get_default_scope(self):
        return ["user"]

    def extract_uid(self, data):
        uid = data.get("id")
        if uid is None:
            raise KeyError("LINUX DO userinfo payload missing required 'id'")
        return str(uid)

    def extract_common_fields(self, data):
        return {
            "username": data.get("username") or "",
            "name": data.get("name") or data.get("username") or "",
            "email": data.get("email") or "",
        }

    def extract_extra_data(self, data):
        cleaned = sanitize_extra_data(data)
        allowed = {
            "id": cleaned.get("id"),
            "username": cleaned.get("username"),
            "name": cleaned.get("name"),
            "avatar_url": cleaned.get("avatar_url"),
            "trust_level": cleaned.get("trust_level"),
            "active": cleaned.get("active"),
            "silenced": cleaned.get("silenced"),
        }
        return {k: v for k, v in allowed.items() if v is not None}


provider_classes = [LinuxDoProvider]
