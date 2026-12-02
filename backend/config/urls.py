from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Mysite 站点控制台"
admin.site.site_title = "Mysite Admin"
admin.site.index_title = "内容与信号管理"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("allauth.urls")),
    path("api/", include("apps.accounts.urls")),
    path("api/", include("apps.articles.urls")),
    path("api/", include("apps.albums.urls")),
    path("api/", include("apps.skills.urls")),
    path("api/", include("apps.signals.urls")),
    path("api/", include("apps.integrations.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
