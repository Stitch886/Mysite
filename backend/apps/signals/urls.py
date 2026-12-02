from django.urls import path

from apps.signals.views import signals_endpoint

urlpatterns = [
    path("signals", signals_endpoint, name="api_signals"),
]
