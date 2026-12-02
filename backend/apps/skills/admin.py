from django.contrib import admin
from django.utils import timezone
from django.utils.html import format_html, format_html_join

from apps.skills.models import SkillGroup


@admin.register(SkillGroup)
class SkillGroupAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "items_preview",
        "item_count",
        "status_badge",
        "sort_order",
        "updated_short",
    )
    list_display_links = ("title",)
    list_filter = ("is_visible",)
    search_fields = ("title", "items_text")
    actions = ("show_selected", "hide_selected")
    fieldsets = (
        (
            "分组设置",
            {
                "fields": ("title", "sort_order", "is_visible"),
            },
        ),
        (
            "技能标签配置",
            {
                "fields": ("items_text",),
                "description": "可按行填写，或用逗号分隔多个标签；保存后 /about 关于页会自动同步。",
            },
        ),
    )

    @admin.display(description="技能预览")
    def items_preview(self, obj: SkillGroup):
        items = obj.parsed_items()
        if not items:
            return "-"
        badges = format_html_join(
            " ",
            '<span class="ui-pill ui-pill--neutral">{}</span>',
            ((item,) for item in items),
        )
        return format_html('<div style="display:flex;flex-wrap:wrap;gap:6px;">{}</div>', badges)

    @admin.display(description="数量")
    def item_count(self, obj: SkillGroup) -> int:
        return len(obj.parsed_items())

    @admin.display(description="状态", ordering="is_visible")
    def status_badge(self, obj: SkillGroup):
        if obj.is_visible:
            return format_html('<span class="ui-pill ui-pill--sage">公开展示</span>')
        return format_html('<span class="ui-pill ui-pill--amber">已隐藏</span>')

    @admin.display(description="更新时间", ordering="updated_at")
    def updated_short(self, obj: SkillGroup) -> str:
        return timezone.localtime(obj.updated_at).strftime("%Y-%m-%d %H:%M")

    @admin.action(description="公开展示选中分组")
    def show_selected(self, request, queryset):
        queryset.update(is_visible=True)

    @admin.action(description="隐藏选中分组")
    def hide_selected(self, request, queryset):
        queryset.update(is_visible=False)
