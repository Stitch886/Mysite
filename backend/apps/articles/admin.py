from django.contrib import admin
from django.utils.html import format_html

from apps.articles.models import Article, ArticleImage, ArticleView, Tag


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "article_count")
    search_fields = ("name",)

    @admin.display(description="关联文章数")
    def article_count(self, obj: Tag) -> int:
        return obj.articles.count()


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "cover_thumb",
        "title",
        "category_badge",
        "status_badge",
        "featured_badge",
        "published_at",
        "view_count",
        "updated_at",
    )
    list_display_links = ("cover_thumb", "title")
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
                "description": "上传封面图优先；留空时默认使用站点主题封面 /natsume/cover-yuujinchou.jpg。",
            },
        ),
        (
            "Markdown 正文",
            {
                "fields": ("content",),
                "description": "支持标准 Markdown、代码块高亮与 KaTeX 数学公式（$ / $$）。图片可先在「文章配图」上传后复制引用代码。",
            },
        ),
    )

    @admin.display(description="封面")
    def cover_thumb(self, obj: Article):
        src = obj.resolved_cover
        if not obj.cover_image and src.startswith("/natsume/") and src.endswith(("cover-yuujinchou.jpg", "cover-bamboo.jpg")):
            src = f"/static/admin/img/{src.rsplit('/', 1)[-1]}"
        return format_html(
            '<img src="{}" onerror="this.onerror=null;this.src=\'/static/admin/img/cover-yuujinchou.jpg\';" alt="" style="width:54px;height:38px;object-fit:cover;border-radius:8px;border:1px solid rgba(44,44,44,0.12);vertical-align:middle;background:#f4efe6;" />',
            src,
        )

    @admin.display(description="分类", ordering="category")
    def category_badge(self, obj: Article):
        return format_html(
            '<span class="ui-pill ui-pill--neutral">{}</span>',
            obj.category or "随笔",
        )

    @admin.display(description="状态", ordering="status")
    def status_badge(self, obj: Article):
        if obj.status == Article.Status.PUBLISHED:
            return format_html('<span class="ui-pill ui-pill--sage">已发布</span>')
        return format_html('<span class="ui-pill ui-pill--amber">草稿</span>')

    @admin.display(description="首推", ordering="is_featured")
    def featured_badge(self, obj: Article):
        if obj.is_featured:
            return format_html('<span class="ui-pill ui-pill--seal">置顶</span>')
        return format_html('<span style="color:#9e9589;">—</span>')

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
    list_display = ("image_preview", "title", "markdown_snippet", "uploaded_at")
    list_display_links = ("image_preview", "title")
    search_fields = ("title",)

    @admin.display(description="预览")
    def image_preview(self, obj: ArticleImage):
        if not obj.image:
            return "-"
        return format_html(
            '<img src="{}" alt="" style="width:48px;height:48px;object-fit:cover;border-radius:8px;border:1px solid rgba(44,44,44,0.12);background:#f4efe6;" />',
            obj.image.url,
        )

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
