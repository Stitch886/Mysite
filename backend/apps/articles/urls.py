from django.urls import path

from apps.articles.views import (
    article_detail,
    article_list,
    article_views,
    category_list,
    saying_list,
)

urlpatterns = [
    path("sayings", saying_list, name="api_saying_list"),
    path("categories", category_list, name="api_category_list"),
    path("articles", article_list, name="api_article_list"),
    path("articles/<int:article_id>", article_detail, name="api_article_detail"),
    path("views", article_views, name="api_article_views"),
]
