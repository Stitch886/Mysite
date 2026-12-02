from django.urls import path

from apps.albums.views import album_list, home_photo_list

urlpatterns = [
    path("albums", album_list, name="api_album_list"),
    path("home-photos", home_photo_list, name="api_home_photo_list"),
]
