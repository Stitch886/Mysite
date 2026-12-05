from django.db import migrations


def migrate_categories_forward(apps, schema_editor):
    Article = apps.get_model("articles", "Article")
    Category = apps.get_model("articles", "Category")

    order_counter = 1
    cache: dict[str, object] = {}

    for article in Article.objects.all().order_by("id"):
        raw_name = (article.category or "").strip() or "随笔"
        cat = cache.get(raw_name)
        if cat is None:
            cat, created = Category.objects.get_or_create(
                name=raw_name,
                defaults={"sort_order": order_counter, "is_visible": True},
            )
            if created:
                order_counter += 1
            cache[raw_name] = cat
        article.category_obj = cat
        article.save(update_fields=["category_obj"])


def migrate_categories_backward(apps, schema_editor):
    Article = apps.get_model("articles", "Article")
    for article in Article.objects.select_related("category_obj").all():
        if article.category_obj:
            article.category = article.category_obj.name
            article.save(update_fields=["category"])


class Migration(migrations.Migration):
    dependencies = [
        ("articles", "0003_add_category_model"),
    ]

    operations = [
        migrations.RunPython(migrate_categories_forward, migrate_categories_backward),
    ]
