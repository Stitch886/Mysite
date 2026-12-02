from datetime import date

from django.core.management.base import BaseCommand

from apps.articles.models import Article, ArticleView, Tag

SAMPLE_ARTICLES = [
    {
        "title": "写在友人帐第一页：只要有想见的人，就不再是孤身一人",
        "category": "随笔",
        "excerpt": "在八原的微风与宣纸墨香之间，搭好这座属于自己的小站，记录代码、光影与值得珍藏的日常。",
        "cover_url": "/natsume/cover-yuujinchou.jpg",
        "read_time": "3 minutes",
        "is_featured": True,
        "published_at": date(2026, 12, 1),
        "tags": ["夏目友人帐", "随笔", "建站手记"],
        "content": (
            "## 缘侧午后，翻开新的一页\n\n"
            "> 「只要有想见的人，就不再是孤身一人。」\n\n"
            "总觉得宣纸底色、朱砂印章和《夏目友人帐》里八原的微风有种天然的默契——温柔、克制，又带着一点让人安心的旧时光气息。\n\n"
            "于是把这座采用 **Vue 3 + Django 5.2** 构建的小站，也照着喜欢的模样重新装修了一遍：\n\n"
            "- **第一屏**：暮色杉林参道、石灯笼与飘落的暖金萤火\n"
            "- **画廊书架**：春樱、夏云、秋枫与冬雪四册立体翻页图册\n"
            "- **星空留言板**：守望森林的灵狐信标与深夜寄信微窗\n\n"
            "```python\n"
            "def book_of_friends():\n"
            "    return '愿此心温柔，自有微光'\n"
            "```\n"
        ),
    },
    {
        "title": "八原四季与技术手记：Vue 3 + Django 5.2 单人站点架构笔记",
        "category": "技术",
        "excerpt": "记录宣纸风前后端一体化、Google / LINUX DO 单管理员免密登录，以及后台管理界面的统一装修。",
        "cover_url": "/natsume/album-summer.jpg",
        "read_time": "5 minutes",
        "is_featured": False,
        "published_at": date(2026, 12, 2),
        "tags": ["Vue3", "Django5", "OAuth2"],
        "content": (
            "## 如同一本只归站主保管的友人帐\n\n"
            "1. **严格单管理员鉴权**：彻底关闭公开注册，仅允许通过服务端 `OWNER_GOOGLE_EMAIL` 引导或已绑定站主账号的 Google OIDC / LINUX DO 登录。\n"
            "2. **统一视觉温度**：无论是前台阅读页，还是 Django Admin 与 Allauth 登录页，都统一为 `#FAF7F2` 宣纸底色与 `#A82824` 印章红。\n"
            "3. **轻盈流畅交互**：保留 `KeepAlive` 状态缓存、Markdown 代码高亮与 KaTeX 公式排版（如 $E = mc^2$）。\n"
        ),
    },
    {
        "title": "晴日绿竹间：关于记录生活与写作的几个习惯",
        "category": "日常",
        "excerpt": "留下一盏清茶、一本手账和一段随时可以翻阅的记忆。",
        "cover_url": "/natsume/cover-bamboo.jpg",
        "read_time": "4 minutes",
        "is_featured": False,
        "published_at": date(2026, 12, 2),
        "tags": ["日常", "阅读", "八原"],
        "content": (
            "## 慢慢写，慢慢收进相册与文章\n\n"
            "很多时刻当时觉得寻常，过了一段时间再翻看，却会发现正是这些细碎的片段构成了一年又一年。\n\n"
            "- 遇到喜欢的旋律，收进播放器歌单\n"
            "- 拍到好看的天空与街道，装订进立体书架\n"
            "- 写下折腾技术或读完一本书后的想法，发布到随笔页\n"
        ),
    },
]


class Command(BaseCommand):
    help = "初始化《夏目友人帐》主题示例文章（幂等，若已有文章则跳过）"

    def handle(self, *args, **options):
        if Article.objects.exists():
            self.stdout.write(self.style.WARNING("数据库中已存在文章，跳过示例初始化。"))
            return

        for item in SAMPLE_ARTICLES:
            article = Article.objects.create(
                title=item["title"],
                category=item["category"],
                excerpt=item["excerpt"],
                cover_url=item.get("cover_url", ""),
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

        self.stdout.write(self.style.SUCCESS(f"已成功写入 {len(SAMPLE_ARTICLES)} 篇示例文章。"))
