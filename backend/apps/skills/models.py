import re

from django.core.exceptions import ValidationError
from django.db import models


class SkillGroup(models.Model):
    title = models.CharField("分组名称", max_length=64)
    items_text = models.TextField(
        "技能标签",
        help_text="一行一个技能名称，或使用英文/中文逗号分隔（例如：Vue 3, TypeScript, Vite, CSS）。",
    )
    sort_order = models.IntegerField(
        "排序权重", default=0, db_index=True, help_text="数字越小越靠前。"
    )
    is_visible = models.BooleanField("公开展示", default=True, db_index=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        verbose_name = "技术栈分组"
        verbose_name_plural = "技术栈分组"
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return self.title

    def parsed_items(self) -> list[str]:
        parts = re.split(r"[\r\n,，]+", self.items_text or "")
        seen: set[str] = set()
        items: list[str] = []
        for raw in parts:
            label = raw.strip()
            if label and label not in seen:
                seen.add(label)
                items.append(label)
        return items

    def clean(self) -> None:
        super().clean()
        if not self.parsed_items():
            raise ValidationError({"items_text": "请至少填写一个技能标签。"})
