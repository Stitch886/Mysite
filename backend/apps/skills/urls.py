from django.urls import path

from apps.skills.views import skill_group_list

urlpatterns = [
    path("skills", skill_group_list, name="api_skill_group_list"),
]
