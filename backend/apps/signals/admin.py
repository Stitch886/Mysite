from django.contrib import admin
from django.core.cache import cache
from django.utils import timezone
from django.utils.html import format_html

from apps.signals.models import Signal

APPROVED_SIGNALS_CACHE_KEY = "signals:approved:v1"


@admin.register(Signal)
class SignalAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "source",
        "short_message",
        "status_badge",
        "freq",
        "date",
        "reviewed_by",
        "created_at",
    )
    list_display_links = ("id", "source", "short_message")
    list_filter = ("status", "created_at")
    search_fields = ("source", "message", "client_ip")
    readonly_fields = ("freq", "date", "client_ip", "reviewed_by", "reviewed_at", "created_at")
    actions = ("approve_selected", "reject_selected")

    @admin.display(description="留言内容")
    def short_message(self, obj: Signal) -> str:
        text = (obj.message or "").strip()
        return text if len(text) <= 46 else f"{text[:46]}..."

    @admin.display(description="审核状态", ordering="status")
    def status_badge(self, obj: Signal):
        if obj.status == Signal.Status.APPROVED:
            return format_html('<span class="ui-pill ui-pill--sage">已通过</span>')
        if obj.status == Signal.Status.REJECTED:
            return format_html('<span class="ui-pill ui-pill--seal">已拒绝</span>')
        return format_html('<span class="ui-pill ui-pill--amber">待审核</span>')

    @admin.action(description="通过选中留言")
    def approve_selected(self, request, queryset):
        queryset.update(
            status=Signal.Status.APPROVED,
            reviewed_by=request.user,
            reviewed_at=timezone.now(),
        )
        cache.delete(APPROVED_SIGNALS_CACHE_KEY)

    @admin.action(description="拒绝选中留言")
    def reject_selected(self, request, queryset):
        queryset.update(
            status=Signal.Status.REJECTED,
            reviewed_by=request.user,
            reviewed_at=timezone.now(),
        )
        cache.delete(APPROVED_SIGNALS_CACHE_KEY)

    def save_model(self, request, obj, form, change):
        if change and "status" in form.changed_data:
            obj.reviewed_by = request.user
            obj.reviewed_at = timezone.now()
        super().save_model(request, obj, form, change)
        cache.delete(APPROVED_SIGNALS_CACHE_KEY)
