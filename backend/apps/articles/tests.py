from datetime import date

from django.test import Client, TestCase

from apps.articles.models import Article, Tag


class ArticleApiTests(TestCase):
    def setUp(self):
        self.client = Client()
        tag = Tag.objects.create(name="Django5")
        self.published = Article.objects.create(
            title="已发布文章",
            category="后端",
            excerpt="摘要",
            content="# 标题\n正文",
            status=Article.Status.PUBLISHED,
            is_featured=True,
            published_at=date(2026, 12, 1),
        )
        self.published.tags.add(tag)

        self.draft = Article.objects.create(
            title="草稿文章",
            category="杂谈",
            excerpt="草稿摘要",
            content="草稿内容",
            status=Article.Status.DRAFT,
            published_at=date(2026, 12, 2),
        )

    def test_list_excludes_drafts(self):
        resp = self.client.get("/api/articles")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()["data"]
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["id"], self.published.id)
        self.assertEqual(data[0]["tags"], ["Django5"])
        self.assertNotIn("content", data[0])

    def test_detail_returns_published_and_404_for_draft(self):
        resp = self.client.get(f"/api/articles/{self.published.id}")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()["data"]["content"], "# 标题\n正文")

        draft_resp = self.client.get(f"/api/articles/{self.draft.id}")
        self.assertEqual(draft_resp.status_code, 404)

    def test_views_increment_and_batch_query(self):
        post_resp = self.client.post(f"/api/views?id={self.published.id}")
        self.assertEqual(post_resp.status_code, 200)
        self.assertEqual(post_resp.json()["views"], 1)

        post_resp2 = self.client.post(f"/api/views?id={self.published.id}")
        self.assertEqual(post_resp2.json()["views"], 2)

        batch_resp = self.client.get(f"/api/views?ids={self.published.id},999")
        self.assertEqual(batch_resp.status_code, 200)
        self.assertEqual(
            batch_resp.json()["views"],
            {str(self.published.id): 2, "999": 0},
        )

        draft_view_resp = self.client.post(f"/api/views?id={self.draft.id}")
        self.assertEqual(draft_view_resp.status_code, 404)
