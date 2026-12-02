from django.core.exceptions import ValidationError
from django.db import models


class Album(models.Model):
    class SpineTheme(models.TextChoices):
        VIEWS = "views", "八原山湖（青绿书脊）"
        HOLIDAY = "holiday", "纸墨流年（米白书脊）"
        PERSONS = "persons", "庭前秋千（暖粉书脊）"
        CUSTOM = "custom", "掌心星光（霁蓝书脊）"
        GAME = "game", "古剑山风（灰茶书脊）"
        PLAIN = "", "素纸纯色（无插画）"

    title = models.CharField("画册标题", max_length=100)
    spine_theme = models.CharField(
        "书脊主题",
        max_length=24,
        choices=SpineTheme.choices,
        blank=True,
        default=SpineTheme.PLAIN,
        help_text="控制 /photo 3D 书架中画册书脊的配色与纹样。",
    )
    cover_image = models.ImageField(
        "上传封面图", upload_to="albums/covers/%Y/%m/", blank=True, null=True
    )
    cover_url = models.CharField(
        "封面路径 / 外链",
        max_length=500,
        blank=True,
        default="",
        help_text="上传封面图优先；未上传时可填站点静态路径（如 /natsume/album-summer.jpg）或图床外链。",
    )
    sort_order = models.IntegerField(
        "排序权重", default=0, db_index=True, help_text="数字越小越靠前。"
    )
    is_published = models.BooleanField("公开展示", default=True, db_index=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        verbose_name = "画册"
        verbose_name_plural = "画册"
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return self.title

    @property
    def resolved_cover(self) -> str:
        if self.cover_image:
            return self.cover_image.url
        return self.cover_url.strip() or "/natsume/album-summer.jpg"


class Photo(models.Model):
    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        related_name="photos",
        verbose_name="所属画册",
        blank=True,
        null=True,
        help_text="可留空（仅勾选“首页轮播展示”时可不归入任何画册）。",
    )
    title = models.CharField("标题 / 描述", max_length=160, blank=True, default="")
    image = models.ImageField(
        "上传图片", upload_to="albums/photos/%Y/%m/", blank=True, null=True
    )
    image_url = models.CharField(
        "图片路径 / 外链",
        max_length=500,
        blank=True,
        default="",
        help_text="上传图片优先；未上传时可填静态路径或图床外链。",
    )
    show_in_home = models.BooleanField(
        "首页轮播展示",
        default=False,
        db_index=True,
        help_text="勾选后将出现在博客首页第二屏右上角的相册轮播卡片中。",
    )
    is_published = models.BooleanField("公开展示", default=True, db_index=True)
    sort_order = models.IntegerField(
        "排序权重", default=0, db_index=True, help_text="数字越小越靠前。"
    )
    uploaded_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "相册照片"
        verbose_name_plural = "相册照片"
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return self.title or (self.image.name if self.image else self.image_url) or f"照片 #{self.pk}"

    def clean(self) -> None:
        super().clean()
        if not self.image and not (self.image_url or "").strip():
            raise ValidationError("请上传图片文件，或填写图片路径 / 外链。")

    @property
    def resolved_url(self) -> str:
        if self.image:
            return self.image.url
        return (self.image_url or "").strip()
