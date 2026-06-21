from __future__ import annotations

import argparse
import json
from pathlib import Path

from .browser_apply import build_application_packet
from .config import load_config, load_profile
from .cover_letter import write_cover_letter
from .models import ApplicationRecord, JobPosting
from .search import find_jobs
from .tracker import list_applications, upsert_application


def _paths(config: dict) -> tuple[Path, Path]:
    app_cfg = config.get("application", {})
    output_dir = Path(app_cfg.get("output_dir", "applications"))
    db_path = Path(app_cfg.get("database", output_dir / "applications.sqlite3"))
    return output_dir, db_path


def cmd_init(args: argparse.Namespace) -> int:
    from .config import create_default_config
    create_default_config(Path(args.config))
    print(f"Created {args.config}. Edit it and place your resume before running searches.")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    config = load_config(Path(args.config))
    profile = load_profile(config)
    output_dir, db_path = _paths(config)
    queries = args.query or config.get("search", {}).get("queries", [])
    jobs = find_jobs(queries, limit=args.limit)
    for job in jobs:
        cover = write_cover_letter(profile, job, output_dir)
        packet = build_application_packet(profile, job, cover)
        packet_path = cover.parent / "application_packet.txt"
        packet_path.write_text(packet, encoding="utf-8")
        upsert_application(db_path, ApplicationRecord(job=job, cover_letter_path=str(cover), status="draft"))
        print(json.dumps({"company": job.company, "title": job.title, "url": job.url, "packet": str(packet_path)}))
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    config = load_config(Path(args.config))
    profile = load_profile(config)
    output_dir, db_path = _paths(config)
    job = JobPosting(title=args.title, company=args.company, url=args.url, description=args.description, location=args.location)
    cover = write_cover_letter(profile, job, output_dir)
    packet_path = cover.parent / "application_packet.txt"
    packet_path.write_text(build_application_packet(profile, job, cover), encoding="utf-8")
    upsert_application(db_path, ApplicationRecord(job=job, cover_letter_path=str(cover), status="draft"))
    print(f"Created draft packet: {packet_path}")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    config = load_config(Path(args.config))
    _, db_path = _paths(config)
    rows = list_applications(db_path)
    for company, title, status, url in rows:
        print(f"{status:12} | {company} | {title} | {url}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Human-in-the-loop job hunting automation assistant")
    parser.add_argument("--config", default="jobhunter.json", help="Path to JSON configuration")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init", help="Create a starter configuration file")
    init.set_defaults(func=cmd_init)

    search = sub.add_parser("search", help="Find jobs and create draft application packets")
    search.add_argument("--query", action="append", help="Search query; can be repeated")
    search.add_argument("--limit", type=int, default=10)
    search.set_defaults(func=cmd_search)

    add = sub.add_parser("add", help="Create a packet for a specific job posting")
    add.add_argument("--title", required=True)
    add.add_argument("--company", required=True)
    add.add_argument("--url", required=True)
    add.add_argument("--description", default="")
    add.add_argument("--location", default="")
    add.set_defaults(func=cmd_add)

    status = sub.add_parser("status", help="List tracked applications")
    status.set_defaults(func=cmd_status)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)
