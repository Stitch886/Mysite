from django.urls import path

from apps.accounts.views import auth_logout, auth_me

urlpatterns = [
    path("auth/me", auth_me, name="api_auth_me"),
    path("auth/logout", auth_logout, name="api_auth_logout"),
]
