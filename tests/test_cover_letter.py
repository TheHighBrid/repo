from jobhunter.cover_letter import generate_cover_letter
from jobhunter.models import JobPosting, Profile


def test_cover_letter_adapts_to_posting_keywords():
    profile = Profile(name="Ada Lovelace", email="ada@example.com", skills=["Python", "SQL"])
    job = JobPosting(title="Data Engineer", company="Acme", url="https://example.com", description="Build Python and SQL pipelines")

    letter = generate_cover_letter(profile, job)

    assert "Data Engineer" in letter
    assert "Acme" in letter
    assert "Python, SQL" in letter
