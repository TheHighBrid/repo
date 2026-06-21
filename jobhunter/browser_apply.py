from __future__ import annotations

from pathlib import Path

from .models import JobPosting, Profile


FIELD_HINTS = {
    "name": ("name", "full name", "candidate name"),
    "email": ("email", "e-mail"),
    "phone": ("phone", "mobile"),
    "location": ("location", "city", "address"),
    "linkedin": ("linkedin",),
    "portfolio": ("portfolio", "website", "github"),
}


def build_application_packet(profile: Profile, job: JobPosting, cover_letter_path: Path) -> str:
    """Return a review checklist for manual or Playwright-assisted applications.

    The project intentionally keeps final submission human-in-the-loop because many
    job boards prohibit unattended bots and some forms include legal attestations.
    """
    return f"""Application packet ready for review

Role: {job.title}
Company: {job.company}
URL: {job.url}
Resume: {profile.resume_path}
Cover letter: {cover_letter_path}

Suggested form values:
- Full name: {profile.name}
- Email: {profile.email}
- Phone: {profile.phone}
- Location: {profile.location}
- LinkedIn: {profile.linkedin}
- Portfolio: {profile.portfolio}
- Work authorization: {profile.work_authorization}

Open the URL, review every answer, upload the listed files, and submit only when accurate.
"""
