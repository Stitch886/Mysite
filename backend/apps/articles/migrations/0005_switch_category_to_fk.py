from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("articles", "0004_migrate_article_categories"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="article",
            name="category",
        ),
        migrations.RenameField(
            model_name="article",
            old_name="category_obj",
            new_name="category",
        ),
    ]
