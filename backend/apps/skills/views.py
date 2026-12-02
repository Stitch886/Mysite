from django.http import JsonResponse
from django.views.decorators.http import require_GET

from apps.skills.models import SkillGroup


@require_GET
def skill_group_list(request):
    groups = SkillGroup.objects.filter(is_visible=True).order_by("sort_order", "id")
    data = [
        {
            "id": group.id,
            "title": group.title,
            "items": group.parsed_items(),
        }
        for group in groups
        if group.parsed_items()
    ]
    return JsonResponse({"success": True, "data": data})
