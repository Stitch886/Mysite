from datetime import date

from django.core.management.base import BaseCommand

from apps.articles.models import Article, ArticleView, Tag

SAMPLE_ARTICLES = [
    {
        "title": "你好，我的新博客",
        "category": "前端",
        "excerpt": "基于 Vue 3 动效前台与 Django 5.2 + OAuth 单人后台构建的新站点第一篇文章。",
        "read_time": "3 minutes",
        "is_featured": True,
        "published_at": date(2026, 12, 1),
        "tags": ["Vue3", "Django5", "博客重构"],
        "content": (
            "## 欢迎来到我的站点\n\n"
            "这是迁移到 **Django 5.2 + PostgreSQL** 后端后的第一篇示例文章。\n\n"
            "- 前台保留了宣纸纹理加载屏、Swiper 纵向切屏、天气粒子卡与全局音乐播放器\n"
            "- 后台通过 Google OIDC 与 LINUX DO OAuth 2.0 双通道登录，并严格限制仅站主本人可进入\n"
            "- 文章支持直接在 Django Admin 中使用 Markdown、代码高亮与 KaTeX 公式发布\n\n"
            "```python\n"
            "def hello_blog():\n"
            "    return 'Smooth UI + Solid Django Backend'\n"
            "```\n\n"
            "行内公式示例：$E = mc^2$\n"
        ),
    },
    {
        "title": "站内架构笔记：为什么选择单人 OAuth + Django Admin",
        "category": "后端",
        "excerpt": "记录将 Node.js Serverless 重构为 Django 5.2，并接入 Google 与 LINUX DO 双登录的设计取舍。",
        "read_time": "5 minutes",
        "is_featured": False,
        "published_at": date(2026, 12, 2),
        "tags": ["OAuth2", "allauth", "架构"],
        "content": (
            "## 架构亮点\n\n"
            "1. **拒绝冗余账户系统**：关闭公开注册，所有第三方登录回调必须命中预先绑定的站主记录。\n"
            "2. **2C2G 轻量友好**：静态前端与媒体资源由 Nginx 直接下发，Django 专注动态 API 与内容发布。\n"
        ),
    },
]


class Command(BaseCommand):
    help = "初始化少量原创示例文章（幂等，若已有文章则跳过）"

    def handle(self, *args, **options):
        if Article.objects.exists():
            self.stdout.write(self.style.WARNING("数据库中已存在文章，跳过示例初始化。"))
            return

        for item in SAMPLE_ARTICLES:
            article = Article.objects.create(
                title=item["title"],
                category=item["category"],
                excerpt=item["excerpt"],
                read_time=item["read_time"],
                is_featured=item["is_featured"],
                published_at=item["published_at"],
                status=Article.Status.PUBLISHED,
                content=item["content"],
            )
            for tag_name in item["tags"]:
                tag, _ = Tag.objects.get_or_create(name=tag_name)
                article.tags.add(tag)
            ArticleView.objects.get_or_create(article=article, defaults={"views": 1})

        self.stdout.write(self.style.SUCCESS("已成功写入 2 篇示例文章。"))
