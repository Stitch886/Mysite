from django.contrib import admin
from django.core.cache import cache
from django.utils import timezone

from apps.signals.models import Signal

APPROVED_SIGNALS_CACHE_KEY = "signals:approved:v1"


@admin.register(Signal)
class SignalAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "source",
        "message",
        "status",
        "freq",
        "date",
        "reviewed_by",
        "created_at",
    )
    list_filter = ("status", "created_at")
    search_fields = ("source", "message", "client_ip")
    readonly_fields = ("freq", "date", "client_ip", "reviewed_by", "reviewed_at", "created_at")
    actions = ("approve_selected", "reject_selected")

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
