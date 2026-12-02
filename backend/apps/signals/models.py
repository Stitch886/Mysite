from django.conf import settings
from django.db import models


class Signal(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "待审核"
        APPROVED = "approved", "已通过"
        REJECTED = "rejected", "已拒绝"

    source = models.CharField("昵称", max_length=12)
    message = models.CharField("留言内容", max_length=120)
    freq = models.CharField("信标频段", max_length=32)
    date = models.CharField("展示日期", max_length=16)
    status = models.CharField(
        "审核状态",
        max_length=16,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )
    client_ip = models.CharField("访客 IP", max_length=64, blank=True, default="")
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reviewed_signals",
        verbose_name="审核人",
    )
    reviewed_at = models.DateTimeField("审核时间", null=True, blank=True)
    created_at = models.DateTimeField("提交时间", auto_now_add=True, db_index=True)

    class Meta:
        verbose_name = "信标留言"
        verbose_name_plural = "信标留言"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"[{self.get_status_display()}] {self.source}: {self.message}"
