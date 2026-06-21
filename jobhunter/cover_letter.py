from __future__ import annotations

import re
from pathlib import Path

from .models import JobPosting, Profile


def _keywords(text: str, skills: list[str], limit: int = 6) -> list[str]:
    lowered = text.lower()
    matched = [skill for skill in skills if skill.lower() in lowered]
    if matched:
        return matched[:limit]
    words = re.findall(r"[A-Za-z][A-Za-z+#.]{2,}", text)
    boring = {"and", "the", "with", "for", "you", "our", "are", "this", "that", "will", "from", "your"}
    unique: list[str] = []
    for word in words:
        if word.lower() not in boring and word.lower() not in [u.lower() for u in unique]:
            unique.append(word)
        if len(unique) >= limit:
            break
    return unique


def generate_cover_letter(profile: Profile, job: JobPosting) -> str:
    keywords = _keywords(job.description, profile.skills)
    skill_sentence = ", ".join(keywords) if keywords else "the requirements in the posting"
    return f"""{profile.name}
{profile.email}{(' | ' + profile.phone) if profile.phone else ''}{(' | ' + profile.location) if profile.location else ''}

Dear {job.company} Hiring Team,

I am excited to apply for the {job.title} role. The posting stood out because it calls for strengths in {skill_sentence}, and my background aligns well with those needs.

In my recent work, I have focused on delivering reliable solutions, communicating clearly with stakeholders, and learning quickly in changing environments. I would bring that same practical, outcomes-focused approach to {job.company}.

I have attached my resume for your review. I would welcome the opportunity to discuss how my experience can help your team succeed.

Sincerely,
{profile.name}
"""


def write_cover_letter(profile: Profile, job: JobPosting, output_dir: Path) -> Path:
    safe_company = re.sub(r"[^A-Za-z0-9._-]+", "_", job.company).strip("_") or "company"
    safe_title = re.sub(r"[^A-Za-z0-9._-]+", "_", job.title).strip("_") or "role"
    path = output_dir / safe_company / f"{safe_title}_cover_letter.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(generate_cover_letter(profile, job), encoding="utf-8")
    return path
