from django.db import models
from django.utils import timezone


class Category(models.Model):
    name = models.CharField("分类名称", max_length=64, unique=True)
    sort_order = models.IntegerField("排序权重", default=0, db_index=True, help_text="数字越小越靠前。")
    is_visible = models.BooleanField("前台展示", default=True, db_index=True)

    class Meta:
        verbose_name = "文章分类"
        verbose_name_plural = "文章分类"
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return self.name


class Tag(models.Model):
    name = models.CharField("标签名", max_length=64, unique=True)

    class Meta:
        verbose_name = "标签"
        verbose_name_plural = "标签"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Article(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "草稿"
        PUBLISHED = "published", "已发布"

    title = models.CharField("标题", max_length=200)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="articles",
        verbose_name="分类",
    )
    excerpt = models.TextField("摘要", blank=True, default="")
    content = models.TextField("Markdown 正文", blank=True, default="")
    cover_image = models.ImageField(
        "上传封面图", upload_to="covers/%Y/%m/", blank=True, null=True
    )
    cover_url = models.CharField(
        "封面图路径/URL",
        max_length=500,
        blank=True,
        default="",
        help_text="上传封面图优先；未上传时可使用静态路径或外链。",
    )
    tags = models.ManyToManyField(Tag, verbose_name="标签", blank=True, related_name="articles")
    read_time = models.CharField("预计阅读时长", max_length=40, default="5 minutes")
    status = models.CharField(
        "发布状态", max_length=16, choices=Status.choices, default=Status.DRAFT, db_index=True
    )
    is_featured = models.BooleanField("首页置顶首推", default=False)
    published_at = models.DateField("发布日期", default=timezone.localdate, db_index=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        verbose_name = "文章"
        verbose_name_plural = "文章"
        ordering = ["-is_featured", "-published_at", "-id"]

    def __str__(self) -> str:
        return f"[{self.get_status_display()}] {self.title}"

    @property
    def resolved_cover(self) -> str:
        if self.cover_image:
            return self.cover_image.url
        return self.cover_url or "/natsume/cover-yuujinchou.jpg"


class ArticleImage(models.Model):
    title = models.CharField("图片说明", max_length=120, blank=True, default="")
    image = models.ImageField("图片文件", upload_to="articles/%Y/%m/")
    uploaded_at = models.DateTimeField("上传时间", auto_now_add=True)

    class Meta:
        verbose_name = "文章配图"
        verbose_name_plural = "文章配图"
        ordering = ["-uploaded_at"]

    def __str__(self) -> str:
        return self.title or self.image.name


class ArticleView(models.Model):
    article = models.OneToOneField(
        Article,
        on_delete=models.CASCADE,
        related_name="view_counter",
        verbose_name="文章",
    )
    views = models.PositiveIntegerField("阅读量", default=0)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        verbose_name = "阅读量"
        verbose_name_plural = "阅读量"

    def __str__(self) -> str:
        return f"{self.article.title}: {self.views}"


class Saying(models.Model):
    content = models.TextField("内容")
    published_at = models.DateTimeField("发布时间", default=timezone.now)

    class Meta:
        verbose_name = "随心一说"
        verbose_name_plural = "随心一说"
        ordering = ["-published_at", "-id"]

    def __str__(self) -> str:
        return self.content[:50]
