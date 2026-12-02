from django.urls import path

from apps.articles.views import article_detail, article_list, article_views

urlpatterns = [
    path("articles", article_list, name="api_article_list"),
    path("articles/<int:article_id>", article_detail, name="api_article_detail"),
    path("views", article_views, name="api_article_views"),
]
