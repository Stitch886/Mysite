import hashlib
import json
import random
import time

from django.conf import settings
from django.core.cache import cache
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt, csrf_protect
from django.views.decorators.http import require_http_methods

from apps.signals.admin import APPROVED_SIGNALS_CACHE_KEY
from apps.signals.models import Signal

APPROVED_SIGNALS_TTL = 120


def _get_client_ip(request) -> str:
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR", "unknown")


def _serialize_signal(sig: Signal, *, include_ip: bool = False) -> dict:
    payload = {
        "_id": str(sig.id),
        "id": sig.id,
        "source": sig.source,
        "message": sig.message,
        "freq": sig.freq,
        "date": sig.date,
        "status": sig.status,
        "createdAt": sig.created_at.isoformat(),
    }
    if include_ip:
        payload["clientIp"] = sig.client_ip
    return payload


def _handle_get_signals(request):
    scope = request.GET.get("scope", "").strip().lower()
    if scope == "pending":
        user = request.user
        if not user.is_authenticated:
            return JsonResponse({"success": False, "error": "请先登录站主账号"}, status=401)
        if not (user.is_active and user.is_staff):
            return JsonResponse({"success": False, "error": "无后台管理权限"}, status=403)

        pending = Signal.objects.filter(status=Signal.Status.PENDING).order_by("-created_at")
        return JsonResponse(
            {
                "success": True,
                "data": [_serialize_signal(item, include_ip=True) for item in pending],
                "totalInDb": Signal.objects.count(),
            }
        )

    cached = cache.get(APPROVED_SIGNALS_CACHE_KEY)
    if cached is not None:
        return JsonResponse({"success": True, "data": cached})

    approved = Signal.objects.filter(status=Signal.Status.APPROVED).order_by("-created_at")[:16]
    data = [_serialize_signal(item, include_ip=False) for item in approved]
    cache.set(APPROVED_SIGNALS_CACHE_KEY, data, timeout=APPROVED_SIGNALS_TTL)
    return JsonResponse({"success": True, "data": data})


def _handle_create_signal(request):
    client_ip = _get_client_ip(request)
    ip_hash = hashlib.sha256(client_ip.encode("utf-8")).hexdigest()[:16]
    rate_window = getattr(settings, "SIGNALS_RATE_LIMIT_SECONDS", 60)
    rate_key = f"signals:ratelimit:{ip_hash}"

    last_ts = cache.get(rate_key)
    now_ts = time.time()
    if last_ts is not None and now_ts - last_ts < rate_window:
        retry_after = max(1, int(rate_window - (now_ts - last_ts) + 0.999))
        return JsonResponse(
            {"error": f"提交频繁，请等待 {retry_after} 秒后重试"},
            status=429,
        )

    try:
        body = json.loads(request.body.decode("utf-8")) if request.body else {}
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"error": "请求格式错误"}, status=400)

    raw_source = str(body.get("source") or "")
    raw_message = str(body.get("message") or "")
    clean_source = raw_source.replace("\r", "").replace("\n", "").strip()[:12]
    clean_message = raw_message.strip()[:40]

    if not clean_source or not clean_message:
        return JsonResponse({"error": "昵称和留言内容不能为空"}, status=400)

    now = timezone.localtime()
    freq = f"{random.uniform(1000, 9000):.3f}MHz"
    sig = Signal.objects.create(
        source=clean_source,
        message=clean_message,
        freq=freq,
        date=f"{now.year}.{now.month:02d}",
        status=Signal.Status.PENDING,
        client_ip=client_ip[:64],
    )
    cache.set(rate_key, now_ts, timeout=rate_window)

    return JsonResponse(
        {
            "success": True,
            "id": str(sig.id),
            "message": "留言提交成功，待审核后展示",
        }
    )


@csrf_protect
def _handle_review_signal(request):
    user = request.user
    if not user.is_authenticated:
        return JsonResponse({"success": False, "error": "请先登录站主账号"}, status=401)
    if not (user.is_active and user.is_staff):
        return JsonResponse({"success": False, "error": "无访问权限"}, status=403)

    try:
        body = json.loads(request.body.decode("utf-8")) if request.body else {}
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"error": "请求格式错误"}, status=400)

    sig_id = body.get("id")
    status_val = body.get("status")
    if not sig_id or status_val not in {Signal.Status.APPROVED, Signal.Status.REJECTED}:
        return JsonResponse({"error": "参数不完整"}, status=400)

    sig = Signal.objects.filter(pk=sig_id).first()
    if not sig:
        return JsonResponse({"error": "留言不存在"}, status=404)

    sig.status = status_val
    sig.reviewed_by = user
    sig.reviewed_at = timezone.now()
    sig.save(update_fields=["status", "reviewed_by", "reviewed_at"])
    cache.delete(APPROVED_SIGNALS_CACHE_KEY)

    return JsonResponse({"success": True, "message": f"审核完成（状态：{status_val}）"})


@csrf_exempt
@require_http_methods(["GET", "POST", "PATCH"])
def signals_endpoint(request):
    if request.method == "GET":
        return _handle_get_signals(request)
    if request.method == "POST":
        return _handle_create_signal(request)
    return _handle_review_signal(request)
