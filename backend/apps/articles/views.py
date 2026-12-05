from django.db import transaction
from django.db.models import Count, F, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_http_methods

from apps.articles.models import Article, ArticleView, Category, Saying


def _serialize_article_summary(article: Article) -> dict:
    counter = getattr(article, "view_counter", None)
    return {
        "id": article.id,
        "title": article.title,
        "type": article.category.name if article.category else "未分类",
        "date": article.published_at.isoformat(),
        "readTime": article.read_time,
        "excerpt": article.excerpt,
        "tags": [t.name for t in article.tags.all()],
        "cover": article.resolved_cover,
        "isFeatured": article.is_featured,
        "views": counter.views if counter else 0,
    }


@require_GET
def article_list(request):
    queryset = (
        Article.objects.filter(status=Article.Status.PUBLISHED)
        .select_related("category", "view_counter")
        .prefetch_related("tags")
    )
    items = [_serialize_article_summary(article) for article in queryset]
    return JsonResponse({"success": True, "data": items})


@require_GET
def category_list(request):
    queryset = (
        Category.objects.filter(is_visible=True)
        .annotate(
            published_count=Count(
                "articles",
                filter=Q(articles__status=Article.Status.PUBLISHED),
            )
        )
        .order_by("sort_order", "id")
    )
    items = [
        {
            "id": cat.id,
            "name": cat.name,
            "count": cat.published_count,
        }
        for cat in queryset
    ]
    return JsonResponse({"success": True, "data": items})


@require_GET
def article_detail(request, article_id: int):
    article = get_object_or_404(
        Article.objects.select_related("category", "view_counter").prefetch_related("tags"),
        pk=article_id,
        status=Article.Status.PUBLISHED,
    )
    payload = _serialize_article_summary(article)
    payload["content"] = article.content
    return JsonResponse({"success": True, "data": payload})


def _parse_int_id(raw_value) -> int | None:
    if raw_value is None:
        return None
    try:
        val = int(str(raw_value).strip())
        return val if val > 0 else None
    except (TypeError, ValueError):
        return None


@csrf_exempt
@require_http_methods(["GET", "POST"])
def article_views(request):
    if request.method == "POST":
        raw_id = request.GET.get("id")
        if not raw_id and request.body:
            import json

            try:
                raw_id = json.loads(request.body.decode("utf-8")).get("id")
            except (ValueError, UnicodeDecodeError):
                raw_id = None

        article_id = _parse_int_id(raw_id)
        if not article_id:
            return JsonResponse({"error": "Missing or invalid id"}, status=400)

        article = Article.objects.filter(
            pk=article_id, status=Article.Status.PUBLISHED
        ).first()
        if not article:
            return JsonResponse({"error": "Article not found"}, status=404)

        with transaction.atomic():
            counter, _ = ArticleView.objects.get_or_create(
                article=article, defaults={"views": 0}
            )
            ArticleView.objects.filter(pk=counter.pk).update(views=F("views") + 1)
            counter.refresh_from_db(fields=["views"])

        return JsonResponse({"id": article.id, "views": counter.views})

    # GET: 支持 ?ids=1,2,3 或 ?id=1 或全量返回
    raw_ids = request.GET.get("ids")
    single_id = request.GET.get("id")

    if single_id and not raw_ids:
        article_id = _parse_int_id(single_id)
        if not article_id:
            return JsonResponse({"error": "Invalid id"}, status=400)
        counter = ArticleView.objects.filter(
            article_id=article_id, article__status=Article.Status.PUBLISHED
        ).first()
        return JsonResponse({"id": article_id, "views": counter.views if counter else 0})

    counters = ArticleView.objects.filter(article__status=Article.Status.PUBLISHED)
    if raw_ids:
        parsed_ids = [
            parsed
            for raw in raw_ids.split(",")
            if (parsed := _parse_int_id(raw)) is not None
        ]
        counters_map = {
            str(c.article_id): c.views
            for c in counters.filter(article_id__in=parsed_ids)
        }
        result = {str(aid): counters_map.get(str(aid), 0) for aid in parsed_ids}
        return JsonResponse({"views": result})

    all_map = {str(c.article_id): c.views for c in counters}
    return JsonResponse({"views": all_map})


@require_GET
def saying_list(request):
    items = [
        {
            "id": saying.id,
            "content": saying.content,
            "date": timezone.localtime(saying.published_at).strftime("%Y-%m-%d %H:%M"),
        }
        for saying in Saying.objects.filter(published_at__lte=timezone.now())
    ]
    return JsonResponse({"success": True, "data": items})
