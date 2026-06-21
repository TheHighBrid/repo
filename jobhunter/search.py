from __future__ import annotations

import json
import urllib.parse
import urllib.request
from typing import Iterable

from .models import JobPosting

REMOTIVE_URL = "https://remotive.com/api/remote-jobs"


def search_remotive(query: str, limit: int = 20) -> list[JobPosting]:
    url = f"{REMOTIVE_URL}?{urllib.parse.urlencode({'search': query, 'limit': limit})}"
    with urllib.request.urlopen(url, timeout=30) as response:  # noqa: S310 - user-triggered public API request
        payload = json.loads(response.read().decode("utf-8"))
    jobs = []
    for item in payload.get("jobs", [])[:limit]:
        jobs.append(JobPosting(
            title=item.get("title", "Untitled role"),
            company=item.get("company_name", "Unknown company"),
            url=item.get("url", ""),
            description=item.get("description", ""),
            location=item.get("candidate_required_location", "Remote"),
            source="remotive",
        ))
    return jobs


def find_jobs(queries: Iterable[str], limit: int = 20) -> list[JobPosting]:
    seen: set[str] = set()
    results: list[JobPosting] = []
    for query in queries:
        for job in search_remotive(query, limit=limit):
            key = job.url or f"{job.company}:{job.title}"
            if key not in seen:
                seen.add(key)
                results.append(job)
    return results[:limit]
