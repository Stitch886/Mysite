from django.db.models import Prefetch
from django.http import JsonResponse
from django.views.decorators.http import require_GET

from apps.albums.models import Album, Photo


def _serialize_home_photos() -> list[dict]:
    home_photos = Photo.objects.filter(
        is_published=True, show_in_home=True
    ).order_by("sort_order", "id")
    return [
        {
            "id": photo.id,
            "url": photo.resolved_url,
            "description": photo.title,
        }
        for photo in home_photos
        if photo.resolved_url
    ]


@require_GET
def album_list(request):
    published_photos = Prefetch(
        "photos",
        queryset=Photo.objects.filter(is_published=True).order_by("sort_order", "id"),
    )
    albums = Album.objects.filter(is_published=True).prefetch_related(published_photos)
    data = []
    for album in albums:
        photos_payload = [
            {
                "id": photo.id,
                "title": photo.title,
                "url": photo.resolved_url,
            }
            for photo in album.photos.all()
            if photo.resolved_url
        ]
        data.append(
            {
                "id": album.id,
                "theme": album.spine_theme,
                "title": album.title,
                "cover": album.resolved_cover,
                "photos": photos_payload,
            }
        )
    return JsonResponse(
        {
            "success": True,
            "data": data,
            "homeSlider": _serialize_home_photos(),
        }
    )


@require_GET
def home_photo_list(request):
    return JsonResponse({"success": True, "data": _serialize_home_photos()})
