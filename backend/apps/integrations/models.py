from django.db import models


class GitHubCommit(models.Model):
    repo_name = models.CharField("仓库名", max_length=160)
    sha = models.CharField("提交 SHA", max_length=64)
    message = models.CharField("提交摘要", max_length=300, default="Update code")
    commit_date = models.DateTimeField("提交时间", db_index=True)
    url = models.URLField("提交链接", max_length=500, blank=True, default="")

    class Meta:
        verbose_name = "GitHub 提交记录"
        verbose_name_plural = "GitHub 提交记录"
        ordering = ["-commit_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["repo_name", "sha"],
                name="uniq_repo_commit_sha",
            )
        ]

    def __str__(self) -> str:
        return f"[{self.repo_name}] {self.message[:40]}"
