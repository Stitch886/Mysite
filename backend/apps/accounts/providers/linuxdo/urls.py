from allauth.socialaccount.providers.oauth2.urls import default_urlpatterns

from apps.accounts.providers.linuxdo.provider import LinuxDoProvider

urlpatterns = default_urlpatterns(LinuxDoProvider)
