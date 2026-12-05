from django.contrib import admin
from django.utils import timezone
from django.utils.html import format_html

from apps.articles.models import Article, ArticleImage, ArticleView, Category, Saying, Tag


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "article_count", "status_badge", "sort_order")
    list_display_links = ("name",)
    list_editable = ("sort_order",)
    list_filter = ("is_visible",)
    search_fields = ("name",)
    actions = ("show_selected", "hide_selected")

    @admin.display(description="关联文章数")
    def article_count(self, obj: Category) -> int:
        return obj.articles.count()

    @admin.display(description="前台展示", ordering="is_visible")
    def status_badge(self, obj: Category):
        if obj.is_visible:
            return format_html('<span class="ui-pill ui-pill--sage">显示</span>')
        return format_html('<span class="ui-pill ui-pill--amber">隐藏</span>')

    @admin.action(description="在前台分类栏显示")
    def show_selected(self, request, queryset):
        queryset.update(is_visible=True)

    @admin.action(description="从前台分类栏隐藏")
    def hide_selected(self, request, queryset):
        queryset.update(is_visible=False)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "article_count")
    list_display_links = ("id", "name")
    search_fields = ("name",)

    @admin.display(description="关联文章数")
    def article_count(self, obj: Tag) -> int:
        return obj.articles.count()


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "cover_thumb",
        "title_display",
        "category_badge",
        "status_badge",
        "published_short",
        "view_count",
    )
    list_display_links = ("cover_thumb", "title_display")
    list_select_related = ("category", "view_counter")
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
            '<img src="{}" onerror="this.onerror=null;this.src=\'/static/admin/img/cover-yuujinchou.jpg\';" alt="" style="width:56px;height:38px;object-fit:cover;border-radius:8px;border:1px solid rgba(44,44,44,0.12);vertical-align:middle;background:#f4efe6;" />',
            src,
        )

    @admin.display(description="标题", ordering="title")
    def title_display(self, obj: Article):
        if obj.is_featured:
            return format_html(
                '<span class="article-title-cell"><span>{}</span><span class="ui-pill ui-pill--seal" style="margin-left:8px;">置顶</span></span>',
                obj.title,
            )
        return obj.title

    @admin.display(description="分类", ordering="category__name")
    def category_badge(self, obj: Article):
        return format_html(
            '<span class="ui-pill ui-pill--neutral">{}</span>',
            obj.category.name if obj.category else "未分类",
        )

    @admin.display(description="状态", ordering="status")
    def status_badge(self, obj: Article):
        if obj.status == Article.Status.PUBLISHED:
            return format_html('<span class="ui-pill ui-pill--sage">已发布</span>')
        return format_html('<span class="ui-pill ui-pill--amber">草稿</span>')

    @admin.display(description="发布日期", ordering="published_at")
    def published_short(self, obj: Article) -> str:
        return obj.published_at.strftime("%Y-%m-%d")

    @admin.display(description="阅读量", ordering="view_counter__views")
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
    list_display = ("image_preview", "title", "markdown_snippet", "uploaded_short")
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

    @admin.display(description="上传时间", ordering="uploaded_at")
    def uploaded_short(self, obj: ArticleImage) -> str:
        return timezone.localtime(obj.uploaded_at).strftime("%Y-%m-%d %H:%M")


@admin.register(ArticleView)
class ArticleViewAdmin(admin.ModelAdmin):
    list_display = ("article_title", "article_status", "views", "updated_short")
    list_display_links = ("article_title",)
    readonly_fields = ("article_title", "updated_at")
    fields = ("article_title", "views", "updated_at")
    search_fields = ("article__title",)

    def has_add_permission(self, request) -> bool:
        return False

    @admin.display(description="文章标题", ordering="article__title")
    def article_title(self, obj: ArticleView) -> str:
        return obj.article.title

    @admin.display(description="状态", ordering="article__status")
    def article_status(self, obj: ArticleView):
        if obj.article.status == Article.Status.PUBLISHED:
            return format_html('<span class="ui-pill ui-pill--sage">已发布</span>')
        return format_html('<span class="ui-pill ui-pill--amber">草稿</span>')

    @admin.display(description="最近更新", ordering="updated_at")
    def updated_short(self, obj: ArticleView) -> str:
        return timezone.localtime(obj.updated_at).strftime("%Y-%m-%d %H:%M")


@admin.register(Saying)
class SayingAdmin(admin.ModelAdmin):
    list_display = ("__str__", "published_at")
    search_fields = ("content",)
