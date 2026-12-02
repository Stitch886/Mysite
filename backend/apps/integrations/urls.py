from django.urls import path

from apps.integrations.views import (
    commits_timeline_view,
    contributions_view,
    weather_view,
)

urlpatterns = [
    path("weather", weather_view, name="api_weather"),
    path("contributions", contributions_view, name="api_contributions"),
    path("commits-timeline", commits_timeline_view, name="api_commits_timeline"),
]
