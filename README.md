# JobHunter Assistant: Beginner Tutorial and Implementation Plan

This repository contains a starter command-line app named **JobHunter Assistant**. It helps you organize a job search by finding remote job postings, preparing draft cover letters, creating an application packet, and tracking application status in a local database.

JobHunter is intentionally **human-in-the-loop**. It prepares the materials and shows you what to enter, but you review everything and submit applications yourself. This avoids inaccurate applications, unwanted submissions, and job-board rule violations.

---

## What the tool does

JobHunter automates the repetitive preparation work around applications:

1. Creates a personal configuration file with your name, email, resume path, links, skills, and search preferences.
2. Searches a supported job source for postings matching your queries.
3. Generates a cover-letter draft tailored to each posting.
4. Creates an application packet that lists the job URL, resume path, cover-letter path, and suggested form answers.
5. Saves each application in a local SQLite database so you can monitor status.

## What the tool does not do

JobHunter does **not** currently perform unattended browser submissions. It does not bypass CAPTCHAs, paywalls, login screens, legal attestations, or website terms. A future browser automation layer can be added only for sites that allow automation and only after a review step.

---

## How it works internally

The app is split into small modules so beginners can understand or extend one piece at a time:

| File | Purpose |
| --- | --- |
| `jobhunter/cli.py` | Defines the terminal commands: `init`, `search`, `add`, and `status`. |
| `jobhunter/config.py` | Creates and loads your `jobhunter.json` profile/config file. |
| `jobhunter/search.py` | Searches supported job feeds and converts results into `JobPosting` objects. |
| `jobhunter/cover_letter.py` | Reads a job description, matches your skills, and writes a tailored cover-letter draft. |
| `jobhunter/browser_apply.py` | Builds the application packet you review before manually submitting. |
| `jobhunter/tracker.py` | Stores and lists application records in SQLite. |
| `jobhunter/models.py` | Defines shared data objects such as `Profile`, `JobPosting`, and `ApplicationRecord`. |
| `tests/test_cover_letter.py` | Shows a small automated test for cover-letter adaptation. |

The normal flow is:

```text
Your profile config
        |
        v
Search command or manual add command
        |
        v
JobPosting object
        |
        +--> tailored cover letter text file
        |
        +--> application_packet.txt review checklist
        |
        +--> SQLite application tracker row
```

---

## Requirements

You need:

- Python 3.10 or newer.
- A terminal or command prompt.
- Your resume saved as a PDF, DOCX, or other file you normally upload.
- Basic comfort editing a JSON text file.

No paid API key is required for the current implementation.

---

## Step-by-step beginner tutorial

### Step 1: Open a terminal in the repository

From the repository root, confirm Python can see the package:

```bash
python -m jobhunter --help
```

You should see commands named `init`, `search`, `add`, and `status`.

### Step 2: Create your starter config

Run:

```bash
python -m jobhunter init
```

This creates a file named `jobhunter.json`. That file is ignored by git because it contains your personal information.

### Step 3: Edit `jobhunter.json`

Open `jobhunter.json` in a text editor and replace the placeholder values:

```json
{
  "profile": {
    "name": "Your Real Name",
    "email": "you@example.com",
    "phone": "+1-555-555-5555",
    "location": "United States",
    "resume_path": "resume.pdf",
    "linkedin": "https://www.linkedin.com/in/your-profile",
    "portfolio": "https://your-portfolio.example.com",
    "skills": ["Python", "SQL", "customer support", "project management"],
    "work_authorization": "Authorized to work in the United States"
  },
  "search": {
    "queries": ["software engineer", "automation engineer"],
    "locations": ["remote", "United States"],
    "sources": ["remotive"]
  },
  "application": {
    "require_review_before_submit": true,
    "output_dir": "applications",
    "database": "applications/applications.sqlite3"
  }
}
```

Important fields:

- `name`, `email`, `phone`, and `location` are used in cover letters and form suggestions.
- `resume_path` should point to your resume file.
- `skills` helps the cover-letter generator adapt language to each posting.
- `queries` controls what jobs the search command looks for.
- `output_dir` is where generated packets and letters are saved.

### Step 4: Add your resume

Put your resume file at the path from `resume_path`. For the default config, that means placing a file named:

```text
resume.pdf
```

in the repository root. You can also use an absolute path such as:

```json
"resume_path": "/Users/your-name/Documents/resume.pdf"
```

### Step 5: Search for jobs

Run a search with your own keywords:

```bash
python -m jobhunter search --query "data analyst" --limit 10
```

For every job found, the tool prints a JSON line with the company, title, URL, and application packet path.

Example output shape:

```json
{"company": "Example Co", "title": "Data Analyst", "url": "https://example.com/jobs/123", "packet": "applications/Example_Co/application_packet.txt"}
```

### Step 6: Review generated files

Open the generated folder under `applications/`. Each job has files like:

```text
applications/Example_Co/Data_Analyst_cover_letter.txt
applications/Example_Co/application_packet.txt
```

Read the cover letter carefully. Edit anything that sounds inaccurate, generic, or not like you.

Then open `application_packet.txt`. It contains:

- role title,
- company,
- job URL,
- resume path,
- cover-letter path,
- suggested form values,
- a reminder to review before submitting.

### Step 7: Apply manually

Open the job URL in your browser. Use the packet as your checklist:

1. Confirm the job is real and still open.
2. Confirm the role, location, salary, and requirements fit you.
3. Paste or upload the tailored cover letter if requested.
4. Upload your resume.
5. Enter the suggested profile values.
6. Review every answer.
7. Submit only when the application is accurate.

### Step 8: Track applications

List tracked applications with:

```bash
python -m jobhunter status
```

The current tracker records rows as `draft` when packets are created. You can extend the CLI later with commands such as `mark-submitted`, `mark-interview`, or `mark-rejected`.

### Step 9: Add a job manually

If you find a posting yourself, add it without running a search:

```bash
python -m jobhunter add \
  --title "Operations Analyst" \
  --company "Example Co" \
  --url "https://example.com/jobs/123" \
  --description "Looking for Excel, SQL, reporting, and process improvement experience" \
  --location "Remote"
```

This creates the same cover letter, application packet, and database record as the search flow.

---

## Implementation plan for improving the app

The current project is a safe, beginner-friendly foundation. Below is a practical roadmap for turning it into a more complete job-hunting assistant.

### Phase 1: Make tracking more useful

Add CLI commands to update statuses:

```bash
python -m jobhunter mark --url "https://example.com/jobs/123" --status submitted
python -m jobhunter mark --url "https://example.com/jobs/123" --status interview
python -m jobhunter mark --url "https://example.com/jobs/123" --status rejected
```

Implementation steps:

1. Add an `update_application_status` function in `jobhunter/tracker.py`.
2. Add a `mark` subcommand in `jobhunter/cli.py`.
3. Validate statuses against an allowed list: `draft`, `submitted`, `interview`, `offer`, `rejected`, `withdrawn`.
4. Add tests for status updates.

### Phase 2: Add more job sources

The current search adapter is designed so more sources can be added.

Implementation steps:

1. Create a new function such as `search_greenhouse()` or `search_remoteok()` in `jobhunter/search.py`.
2. Convert each external result into a `JobPosting` object.
3. Update `find_jobs()` to call selected sources from the config.
4. Add deduplication by URL and company/title.
5. Add tests using saved sample API responses.

### Phase 3: Improve cover letters

The current generator uses a simple template and keyword matching.

Implementation steps:

1. Add user-editable templates in a `templates/` folder.
2. Add tone options such as `concise`, `warm`, or `formal`.
3. Add a section that highlights two or three skills from the posting.
4. Add optional support for an LLM provider, but keep a non-AI fallback.
5. Add tests to confirm no placeholder text remains in generated letters.

### Phase 4: Add resume-job matching

Add a score that tells you whether a posting is worth applying to.

Implementation steps:

1. Parse job descriptions into keywords.
2. Compare posting keywords with `profile.skills`.
3. Score jobs by skill overlap, location match, and blocked keywords.
4. Store the score in the SQLite database.
5. Show the score in `status` output.

### Phase 5: Add safe browser assistance

Browser automation should remain review-first.

Implementation steps:

1. Add Playwright as an optional dependency.
2. Create a command such as:

   ```bash
   python -m jobhunter assist --url "https://example.com/jobs/123"
   ```

3. Open a visible browser window, never headless by default.
4. Fill only obvious fields such as name, email, phone, and LinkedIn.
5. Pause before every file upload and before final submit.
6. Never bypass CAPTCHA, login, paywall, or bot protection.
7. Add site-specific adapters only for sites that allow automation.

### Phase 6: Add follow-up reminders

Implementation steps:

1. Add `created_at`, `submitted_at`, and `follow_up_at` columns.
2. Add a command to list applications needing follow-up.
3. Add email template generation for follow-up messages.
4. Export applications to CSV.

---

## Troubleshooting

### `python -m jobhunter` says the package cannot be found

Make sure your terminal is in the repository root. You should see the `jobhunter/` directory in the current folder.

### `init` says it created a config, then another command fails

That is expected the first time if the config was missing. Open `jobhunter.json`, edit it, add your resume path, and run the command again.

### Search returns too few jobs

Try broader queries:

```bash
python -m jobhunter search --query "analyst" --limit 20
python -m jobhunter search --query "customer success" --limit 20
python -m jobhunter search --query "operations" --limit 20
```

### Cover letters are too generic

Improve the `skills` list in `jobhunter.json` and pass richer job descriptions when using `add`. The generator can only tailor based on the profile and posting text it receives.

---

## Safety and privacy notes

- Do not commit `jobhunter.json`, resumes, generated applications, or the SQLite database.
- Review every cover letter before using it.
- Review every form answer before submitting.
- Do not use this tool to spam employers.
- Do not use automation on job boards that prohibit it.
- Do not bypass CAPTCHAs, login restrictions, or anti-bot systems.

---

## Development commands

Run tests:

```bash
python -m pytest -q
```

Show CLI help:

```bash
python -m jobhunter --help
```

Compile-check the package:

```bash
python -m compileall -q jobhunter
```
