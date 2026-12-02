from django.contrib import admin
from django.utils.html import format_html

from apps.articles.models import Article, ArticleImage, ArticleView, Tag


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "category",
        "status",
        "is_featured",
        "published_at",
        "view_count",
        "updated_at",
    )
    list_filter = ("status", "category", "is_featured", "tags")
    search_fields = ("title", "excerpt", "content")
    filter_horizontal = ("tags",)
    date_hierarchy = "published_at"
    actions = ("publish_selected", "mark_draft_selected")
    fieldsets = (
        (
            "基础信息",
            {
                "fields": (
                    "title",
                    "category",
                    "tags",
                    "read_time",
                    "status",
                    "is_featured",
                    "published_at",
                )
            },
        ),
        (
            "封面与摘要",
            {
                "fields": ("cover_image", "cover_url", "excerpt"),
            },
        ),
        (
            "Markdown 正文",
            {
                "fields": ("content",),
                "description": "支持标准 Markdown、代码块高亮与 KaTeX 数学公式（$ / $$）。图片可先在「文章配图」上传后复制 URL。",
            },
        ),
    )

    @admin.display(description="阅读量")
    def view_count(self, obj: Article) -> int:
        counter = getattr(obj, "view_counter", None)
        return counter.views if counter else 0

    @admin.action(description="发布选中文章")
    def publish_selected(self, request, queryset):
        queryset.update(status=Article.Status.PUBLISHED)

    @admin.action(description="撤回为草稿")
    def mark_draft_selected(self, request, queryset):
        queryset.update(status=Article.Status.DRAFT)


@admin.register(ArticleImage)
class ArticleImageAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "markdown_snippet", "uploaded_at")
    search_fields = ("title",)

    @admin.display(description="Markdown 引用")
    def markdown_snippet(self, obj: ArticleImage):
        if not obj.image:
            return "-"
        alt = obj.title or "image"
        return format_html("<code>![{}]({})</code>", alt, obj.image.url)


@admin.register(ArticleView)
class ArticleViewAdmin(admin.ModelAdmin):
    list_display = ("article", "views", "updated_at")
    search_fields = ("article__title",)
