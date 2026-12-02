from django.contrib import admin
from django.utils import timezone
from django.utils.html import format_html

from apps.albums.models import Album, Photo


def _render_thumb(src: str, width: int = 56, height: int = 38):
    if not src:
        return "-"
    return format_html(
        '<img src="{}" onerror="this.onerror=null;this.src=\'/static/admin/img/cover-yuujinchou.jpg\';" alt="" '
        'style="width:{}px;height:{}px;object-fit:cover;border-radius:8px;'
        'border:1px solid rgba(44,44,44,0.12);vertical-align:middle;background:#f4efe6;" />',
        src,
        width,
        height,
    )


class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 1
    fields = ("preview", "title", "image", "image_url", "show_in_home", "is_published", "sort_order")
    readonly_fields = ("preview",)
    ordering = ("sort_order", "id")

    @admin.display(description="预览")
    def preview(self, obj: Photo):
        return _render_thumb(obj.resolved_url, width=52, height=36)


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = (
        "cover_thumb",
        "title",
        "theme_badge",
        "photo_count",
        "status_badge",
        "sort_order",
        "updated_short",
    )
    list_display_links = ("cover_thumb", "title")
    list_filter = ("is_published", "spine_theme")
    search_fields = ("title",)
    inlines = (PhotoInline,)
    actions = ("publish_selected", "hide_selected")
    fieldsets = (
        (
            "画册信息",
            {
                "fields": ("title", "spine_theme", "sort_order", "is_published"),
            },
        ),
        (
            "画册封面",
            {
                "fields": ("cover_image", "cover_url"),
                "description": "支持直接上传封面图片，或填入静态路径 / 图床外链；留空默认使用站点主题封面。",
            },
        ),
    )

    @admin.display(description="封面")
    def cover_thumb(self, obj: Album):
        return _render_thumb(obj.resolved_cover)

    @admin.display(description="书脊主题", ordering="spine_theme")
    def theme_badge(self, obj: Album):
        return format_html(
            '<span class="ui-pill ui-pill--neutral">{}</span>',
            obj.get_spine_theme_display(),
        )

    @admin.display(description="照片数")
    def photo_count(self, obj: Album) -> int:
        return obj.photos.count()

    @admin.display(description="状态", ordering="is_published")
    def status_badge(self, obj: Album):
        if obj.is_published:
            return format_html('<span class="ui-pill ui-pill--sage">公开展示</span>')
        return format_html('<span class="ui-pill ui-pill--amber">已隐藏</span>')

    @admin.display(description="更新时间", ordering="updated_at")
    def updated_short(self, obj: Album) -> str:
        return timezone.localtime(obj.updated_at).strftime("%Y-%m-%d %H:%M")

    @admin.action(description="公开选中画册")
    def publish_selected(self, request, queryset):
        queryset.update(is_published=True)

    @admin.action(description="隐藏选中画册")
    def hide_selected(self, request, queryset):
        queryset.update(is_published=False)


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = (
        "image_thumb",
        "title_or_name",
        "album_badge",
        "home_badge",
        "status_badge",
        "sort_order",
        "uploaded_short",
    )
    list_display_links = ("image_thumb", "title_or_name")
    list_filter = ("show_in_home", "is_published", "album")
    search_fields = ("title", "image_url", "album__title")
    actions = (
        "enable_home_slider",
        "disable_home_slider",
        "publish_selected",
        "hide_selected",
    )
    fieldsets = (
        (
            "基础归属",
            {
                "fields": ("album", "title", "sort_order", "show_in_home", "is_published"),
            },
        ),
        (
            "图片资源",
            {
                "fields": ("image", "image_url"),
                "description": "上传图片文件优先；也可填写外部图床 URL 或静态资源路径。",
            },
        ),
    )

    @admin.display(description="预览")
    def image_thumb(self, obj: Photo):
        return _render_thumb(obj.resolved_url, width=56, height=42)

    @admin.display(description="标题 / 描述", ordering="title")
    def title_or_name(self, obj: Photo) -> str:
        return str(obj)

    @admin.display(description="所属画册", ordering="album__title")
    def album_badge(self, obj: Photo):
        if obj.album:
            return format_html('<span class="ui-pill ui-pill--neutral">{}</span>', obj.album.title)
        return format_html('<span class="ui-pill ui-pill--muted">独立轮播图</span>')

    @admin.display(description="首页轮播", ordering="show_in_home")
    def home_badge(self, obj: Photo):
        if obj.show_in_home:
            return format_html('<span class="ui-pill ui-pill--seal">首页展示</span>')
        return "-"

    @admin.display(description="状态", ordering="is_published")
    def status_badge(self, obj: Photo):
        if obj.is_published:
            return format_html('<span class="ui-pill ui-pill--sage">公开</span>')
        return format_html('<span class="ui-pill ui-pill--amber">隐藏</span>')

    @admin.display(description="上传时间", ordering="uploaded_at")
    def uploaded_short(self, obj: Photo) -> str:
        return timezone.localtime(obj.uploaded_at).strftime("%Y-%m-%d %H:%M")

    @admin.action(description="加入首页轮播")
    def enable_home_slider(self, request, queryset):
        queryset.update(show_in_home=True)

    @admin.action(description="移出首页轮播")
    def disable_home_slider(self, request, queryset):
        queryset.update(show_in_home=False)

    @admin.action(description="公开选中照片")
    def publish_selected(self, request, queryset):
        queryset.update(is_published=True)

    @admin.action(description="隐藏选中照片")
    def hide_selected(self, request, queryset):
        queryset.update(is_published=False)
