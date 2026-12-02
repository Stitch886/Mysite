from unittest.mock import MagicMock, patch

from django.core.cache import cache
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from apps.integrations.models import GitHubCommit


class IntegrationsApiTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = Client()

    def test_weather_validation(self):
        resp = self.client.get("/api/weather?lat=999&lon=10")
        self.assertEqual(resp.status_code, 400)

    @patch("apps.integrations.services.requests.get")
    def test_weather_open_meteo_success(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.raise_for_status.return_value = None
        mock_resp.json.return_value = {
            "current": {"temperature_2m": 22.6, "weather_code": 61}
        }
        mock_get.return_value = mock_resp

        resp = self.client.get("/api/weather?lat=30.5928&lon=114.3055")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertTrue(data["ok"])
        self.assertEqual(data["type"], "rain")
        self.assertEqual(data["temp"], 23)
        self.assertEqual(data["source"], "open-meteo")

    def test_commits_timeline_ordering(self):
        GitHubCommit.objects.create(
            repo_name="blog",
            sha="aaa111",
            message="initial commit",
            commit_date=timezone.now(),
            url="https://github.com/example/blog/commit/aaa111",
        )
        resp = self.client.get("/api/commits-timeline")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["repoName"], "blog")

    @override_settings(GITHUB_USERNAME="")
    def test_contributions_empty_username_returns_empty_list(self):
        resp = self.client.get("/api/contributions")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json(), {"username": "", "weeks": []})

    @override_settings(GITHUB_USERNAME="octocat", GITHUB_TOKEN="tok")
    @patch("apps.integrations.views.fetch_github_contributions")
    def test_contributions_returns_username_and_weeks(self, mock_fetch):
        mock_fetch.return_value = [{"contributionDays": [{"contributionCount": 2, "date": "2026-01-01"}]}]
        resp = self.client.get("/api/contributions")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["username"], "octocat")
        self.assertEqual(len(data["weeks"]), 1)
