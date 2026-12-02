from django.contrib import admin

from apps.integrations.models import GitHubCommit


@admin.register(GitHubCommit)
class GitHubCommitAdmin(admin.ModelAdmin):
    list_display = ("repo_name", "short_sha", "message", "commit_date")
    list_filter = ("repo_name",)
    search_fields = ("repo_name", "message", "sha")

    @admin.display(description="SHA")
    def short_sha(self, obj: GitHubCommit) -> str:
        return obj.sha[:7]
