from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import Profile

DEFAULT_CONFIG = {
    "profile": {
        "name": "Your Name",
        "email": "you@example.com",
        "phone": "+1-555-555-5555",
        "location": "United States",
        "resume_path": "resume.pdf",
        "linkedin": "https://www.linkedin.com/in/your-profile",
        "portfolio": "https://your-portfolio.example.com",
        "skills": ["Python", "automation", "communication"],
        "work_authorization": "Authorized to work in the United States",
    },
    "search": {
        "queries": ["software engineer", "automation engineer"],
        "locations": ["remote", "United States"],
        "sources": ["remotive"],
    },
    "application": {
        "require_review_before_submit": True,
        "output_dir": "applications",
        "database": "applications/applications.sqlite3",
    },
}


def create_default_config(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(DEFAULT_CONFIG, indent=2) + "\n", encoding="utf-8")


def load_config(path: Path) -> dict[str, Any]:
    if not path.exists():
        create_default_config(path)
        raise FileNotFoundError(f"Created starter config at {path}. Edit it, add your resume, then run again.")
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def load_profile(config: dict[str, Any]) -> Profile:
    return Profile.from_dict(config.get("profile", {}))
