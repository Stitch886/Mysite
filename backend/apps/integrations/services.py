from __future__ import annotations

import logging
import time
from datetime import datetime, timezone as dt_timezone

import requests
from django.core.cache import cache
from django.utils import timezone

from apps.integrations.models import GitHubCommit

logger = logging.getLogger(__name__)

SOURCE_TIMEOUT_SECONDS = 3.5
WEATHER_CACHE_TTL = 600
CONTRIB_CACHE_TTL = 1800
TIMELINE_CACHE_TTL = 300
TIMELINE_CACHE_KEY = "integrations:commits_timeline:v1"

TYPE_LABEL = {
    "sun": "Sunny",
    "rain": "Rain",
    "snow": "Snow",
    "thunder": "Storms",
    "wind": "Windy",
}


def wmo_to_type(code: int) -> str:
    if code in (0, 1):
        return "sun"
    if (71 <= code <= 77) or code in (85, 86):
        return "snow"
    if (51 <= code <= 67) or (80 <= code <= 82):
        return "rain"
    if code >= 95:
        return "thunder"
    return "wind"


def desc_to_type(desc: str) -> str:
    text = (desc or "").lower()
    if "sunny" in text or "clear" in text:
        return "sun"
    if any(k in text for k in ("snow", "sleet", "ice", "blizzard")):
        return "snow"
    if "thunder" in text or "storm" in text:
        return "thunder"
    if any(k in text for k in ("rain", "drizzle", "shower")):
        return "rain"
    return "wind"


def _fetch_open_meteo(lat: float, lon: float) -> dict:
    url = (
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
        "&current=temperature_2m,weather_code&timezone=auto"
    )
    resp = requests.get(url, timeout=SOURCE_TIMEOUT_SECONDS)
    resp.raise_for_status()
    data = resp.json()
    current = data.get("current") or {}
    temp = current.get("temperature_2m")
    if temp is None:
        raise ValueError("open-meteo response missing temperature_2m")
    code = current.get("weather_code")
    weather_type = wmo_to_type(int(code) if code is not None else -1)
    return {
        "type": weather_type,
        "temp": round(float(temp)),
        "desc": TYPE_LABEL[weather_type],
        "source": "open-meteo",
    }


def _fetch_wttr(lat: float, lon: float) -> dict:
    url = f"https://wttr.in/{lat},{lon}?format=j1"
    resp = requests.get(
        url,
        headers={"User-Agent": "curl/8.0.1"},
        timeout=SOURCE_TIMEOUT_SECONDS,
    )
    resp.raise_for_status()
    data = resp.json()
    current = (data.get("current_condition") or [{}])[0]
    temp = current.get("temp_C")
    if temp is None:
        raise ValueError("wttr.in response missing temp_C")
    desc_raw = ((current.get("weatherDesc") or [{}])[0]).get("value", "")
    weather_type = desc_to_type(str(desc_raw))
    return {
        "type": weather_type,
        "temp": round(float(temp)),
        "desc": TYPE_LABEL[weather_type],
        "source": "wttr.in",
    }


def fetch_weather_payload(lat: float, lon: float) -> dict:
    cache_key = f"integrations:weather:{lat:.3f}:{lon:.3f}"
    cached = cache.get(cache_key)
    if cached is not None:
        return cached

    errors: list[str] = []
    for fetcher in (_fetch_open_meteo, _fetch_wttr):
        try:
            payload = fetcher(lat, lon)
            payload["fetchedAt"] = int(time.time() * 1000)
            cache.set(cache_key, payload, timeout=WEATHER_CACHE_TTL)
            return payload
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{fetcher.__name__}: {exc}")

    raise RuntimeError(" | ".join(errors))


def fetch_github_contributions(username: str, token: str = "") -> list[dict]:
    cache_key = f"integrations:contributions:{username}"
    cached = cache.get(cache_key)
    if cached is not None:
        return cached

    query = """
    query($username: String!) {
      user(login: $username) {
        contributionsCollection {
          contributionCalendar {
            weeks {
              contributionDays {
                contributionCount
                date
              }
            }
          }
        }
      }
    }
    """
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mysite-Django-Backend",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    resp = requests.post(
        "https://api.github.com/graphql",
        json={"query": query, "variables": {"username": username}},
        headers=headers,
        timeout=4,
    )
    resp.raise_for_status()
    data = resp.json()
    weeks = (
        data.get("data", {})
        .get("user", {})
        .get("contributionsCollection", {})
        .get("contributionCalendar", {})
        .get("weeks", [])
    )
    if isinstance(weeks, list) and weeks:
        cache.set(cache_key, weeks, timeout=CONTRIB_CACHE_TTL)
        return weeks
    return []


def _parse_iso_dt(raw: str | None) -> datetime:
    if not raw:
        return timezone.now()
    try:
        dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=dt_timezone.utc)
        return dt
    except ValueError:
        return timezone.now()


def sync_github_commits_for_user(username: str, token: str = "") -> dict:
    headers = {
        "User-Agent": "Mysite-Django-Sync",
        "Accept": "application/vnd.github.v3+json",
    }
    if token:
        headers["Authorization"] = f"token {token}"

    collected: dict[tuple[str, str], dict] = {}
    logs: list[str] = []

    try:
        ev_resp = requests.get(
            f"https://api.github.com/users/{username}/events?per_page=30",
            headers=headers,
            timeout=8,
        )
        if ev_resp.ok:
            for ev in ev_resp.json():
                if ev.get("type") == "PushEvent":
                    repo_name = (ev.get("repo", {}).get("name") or "").split("/")[-1] or "repo"
                    ev_date = _parse_iso_dt(ev.get("created_at"))
                    for c in ev.get("payload", {}).get("commits", []):
                        sha = c.get("sha")
                        if not sha:
                            continue
                        url = (
                            (c.get("url") or "")
                            .replace("api.github.com/repos", "github.com")
                            .replace("/commits/", "/commit/")
                        )
                        collected[(repo_name, sha)] = {
                            "repo_name": repo_name,
                            "sha": sha,
                            "message": (c.get("message") or "Update code").split("\n")[0][:300],
                            "commit_date": ev_date,
                            "url": url[:500],
                        }
        else:
            logs.append(f"Events HTTP {ev_resp.status_code}")
    except Exception as exc:  # noqa: BLE001
        logs.append(f"Events error: {exc}")

    try:
        repos_resp = requests.get(
            f"https://api.github.com/users/{username}/repos?type=all&per_page=6&sort=pushed&direction=desc",
            headers=headers,
            timeout=8,
        )
        if repos_resp.ok:
            for repo in repos_resp.json():
                owner = (repo.get("owner") or {}).get("login") or username
                repo_name = repo.get("name") or "repo"
                c_resp = requests.get(
                    f"https://api.github.com/repos/{owner}/{repo_name}/commits?per_page=15",
                    headers=headers,
                    timeout=8,
                )
                if not c_resp.ok:
                    continue
                for item in c_resp.json():
                    sha = item.get("sha")
                    if not sha:
                        continue
                    commit_meta = item.get("commit") or {}
                    date_str = (commit_meta.get("author") or {}).get("date") or (
                        commit_meta.get("committer") or {}
                    ).get("date")
                    collected[(repo_name, sha)] = {
                        "repo_name": repo_name,
                        "sha": sha,
                        "message": (commit_meta.get("message") or "Update code").split("\n")[0][:300],
                        "commit_date": _parse_iso_dt(date_str),
                        "url": (item.get("html_url") or "")[:500],
                    }
        else:
            logs.append(f"Repos HTTP {repos_resp.status_code}")
    except Exception as exc:  # noqa: BLE001
        logs.append(f"Repos error: {exc}")

    created_count = 0
    for entry in collected.values():
        _, created = GitHubCommit.objects.update_or_create(
            repo_name=entry["repo_name"],
            sha=entry["sha"],
            defaults={
                "message": entry["message"],
                "commit_date": entry["commit_date"],
                "url": entry["url"],
            },
        )
        if created:
            created_count += 1

    cache.delete(TIMELINE_CACHE_KEY)
    return {
        "scanned": len(collected),
        "created": created_count,
        "total": GitHubCommit.objects.count(),
        "logs": logs,
    }
