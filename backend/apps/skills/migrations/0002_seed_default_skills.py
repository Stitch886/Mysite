from django.db import migrations


DEFAULT_SKILL_GROUPS = [
    {
        "title": "前端",
        "items_text": "Vue 3, TypeScript, Vite, CSS",
        "sort_order": 1,
    },
    {
        "title": "后端",
        "items_text": "Python, Django, Gunicorn, REST API",
        "sort_order": 2,
    },
    {
        "title": "数据库",
        "items_text": "PostgreSQL, SQLite, Cache",
        "sort_order": 3,
    },
    {
        "title": "工具",
        "items_text": "Git, VS Code, Linux, Docker",
        "sort_order": 4,
    },
]


def seed_default_skills(apps, schema_editor):
    SkillGroup = apps.get_model("skills", "SkillGroup")
    if SkillGroup.objects.exists():
        return
    for spec in DEFAULT_SKILL_GROUPS:
        SkillGroup.objects.create(
            title=spec["title"],
            items_text=spec["items_text"],
            sort_order=spec["sort_order"],
            is_visible=True,
        )


def unseed_default_skills(apps, schema_editor):
    SkillGroup = apps.get_model("skills", "SkillGroup")
    SkillGroup.objects.filter(
        title__in=[spec["title"] for spec in DEFAULT_SKILL_GROUPS]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("skills", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_default_skills, unseed_default_skills),
    ]
