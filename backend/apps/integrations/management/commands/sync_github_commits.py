from django.conf import settings
from django.core.management.base import BaseCommand

from apps.integrations.services import sync_github_commits_for_user


class Command(BaseCommand):
    help = "同步 GitHub 最近提交记录到本地数据库（幂等，建议配置为每日定时任务）"

    def add_arguments(self, parser):
        parser.add_argument("--username", type=str, default=None)

    def handle(self, *args, **options):
        username = options["username"] or getattr(settings, "GITHUB_USERNAME", "")
        if not username:
            self.stderr.write("未配置 GITHUB_USERNAME")
            return
        token = getattr(settings, "GITHUB_TOKEN", "")
        result = sync_github_commits_for_user(username, token)
        self.stdout.write(
            self.style.SUCCESS(
                f"同步完成: 扫描 {result['scanned']} 条，新增 {result['created']} 条，总计 {result['total']} 条"
            )
        )
        for line in result["logs"]:
            self.stdout.write(self.style.WARNING(line))
