from django.db import migrations


DEFAULT_ALBUMS = [
    {
        "title": "八原四季",
        "spine_theme": "views",
        "cover_url": "/natsume/album-summer.jpg",
        "sort_order": 1,
        "photos": [
            {"title": "八原之春 · 樱风拂溪桥", "image_url": "/natsume/album-spring.svg", "show_in_home": True, "sort_order": 1},
            {"title": "盛夏铁道 · 晴空与积雨云", "image_url": "/natsume/album-summer.jpg", "show_in_home": True, "sort_order": 2},
            {"title": "秋日参道 · 红叶与石地藏", "image_url": "/natsume/album-autumn.svg", "show_in_home": True, "sort_order": 3},
            {"title": "冬暮暖灯 · 藤原宅初雪", "image_url": "/natsume/album-winter.svg", "show_in_home": True, "sort_order": 4},
        ],
    },
    {
        "title": "纸墨茶香",
        "spine_theme": "holiday",
        "cover_url": "/natsume/cover-yuujinchou.jpg",
        "sort_order": 2,
        "photos": [
            {"title": "缘侧 · 线装友人帐", "image_url": "/natsume/cover-yuujinchou.jpg", "show_in_home": False, "sort_order": 1},
            {"title": "晴日 · 绿竹与远山", "image_url": "/natsume/cover-bamboo.jpg", "show_in_home": False, "sort_order": 2},
        ],
    },
    {
        "title": "守望与伴",
        "spine_theme": "persons",
        "cover_url": "/natsume/player-cover.svg",
        "sort_order": 3,
        "photos": [
            {"title": "夏夜 · 窗畔望新月", "image_url": "/natsume/player-cover.svg", "show_in_home": False, "sort_order": 1},
            {"title": "幽谷 · 林间灵狐影", "image_url": "/natsume/cosmic-spirit.svg", "show_in_home": False, "sort_order": 2},
        ],
    },
    {
        "title": "微光参道",
        "spine_theme": "custom",
        "cover_url": "/natsume/album-spring.svg",
        "sort_order": 4,
        "photos": [
            {"title": "樱舞 · 溪岸石灯", "image_url": "/natsume/album-spring.svg", "show_in_home": False, "sort_order": 1},
            {"title": "秋暮 · 林间红叶阶", "image_url": "/natsume/album-autumn.svg", "show_in_home": False, "sort_order": 2},
            {"title": "冬夜 · 暖灯照瑞雪", "image_url": "/natsume/album-winter.svg", "show_in_home": False, "sort_order": 3},
        ],
    },
]


def seed_default_albums(apps, schema_editor):
    Album = apps.get_model("albums", "Album")
    Photo = apps.get_model("albums", "Photo")
    if Album.objects.exists() or Photo.objects.exists():
        return

    for album_spec in DEFAULT_ALBUMS:
        album = Album.objects.create(
            title=album_spec["title"],
            spine_theme=album_spec["spine_theme"],
            cover_url=album_spec["cover_url"],
            sort_order=album_spec["sort_order"],
            is_published=True,
        )
        for photo_spec in album_spec["photos"]:
            Photo.objects.create(
                album=album,
                title=photo_spec["title"],
                image_url=photo_spec["image_url"],
                show_in_home=photo_spec["show_in_home"],
                is_published=True,
                sort_order=photo_spec["sort_order"],
            )


def unseed_default_albums(apps, schema_editor):
    Album = apps.get_model("albums", "Album")
    Album.objects.filter(
        title__in=[spec["title"] for spec in DEFAULT_ALBUMS]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("albums", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_default_albums, unseed_default_albums),
    ]
