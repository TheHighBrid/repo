from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass(slots=True)
class Profile:
    name: str
    email: str
    phone: str = ""
    location: str = ""
    resume_path: str = "resume.pdf"
    linkedin: str = ""
    portfolio: str = ""
    skills: list[str] = field(default_factory=list)
    work_authorization: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Profile":
        return cls(
            name=data.get("name", ""),
            email=data.get("email", ""),
            phone=data.get("phone", ""),
            location=data.get("location", ""),
            resume_path=data.get("resume_path", "resume.pdf"),
            linkedin=data.get("linkedin", ""),
            portfolio=data.get("portfolio", ""),
            skills=list(data.get("skills", [])),
            work_authorization=data.get("work_authorization", ""),
        )


@dataclass(slots=True)
class JobPosting:
    title: str
    company: str
    url: str
    description: str = ""
    location: str = ""
    source: str = "manual"
    discovered_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


@dataclass(slots=True)
class ApplicationRecord:
    job: JobPosting
    cover_letter_path: str
    status: str = "draft"
    notes: str = ""
    updated_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
