#!/usr/bin/env python3
"""List Horizon Mentor items that need attention.

Run by the SessionStart hook (.claude/settings.json). First creates any missing
memory/ file from templates/memory/ (never overwrites), then prints the journey
state, the moves that fit the current stage, a short profile summary, and due
items. Claude Code adds the output to the session context. Prints nothing when there is nothing to say.

Standard library only. Usage:
    python scripts/due.py [--today YYYY-MM-DD]
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEMORY = ROOT / "memory"
TEMPLATES = ROOT / "templates" / "memory"
AGENTS = ROOT / "AGENTS.md"

PROFILE_VALUE_CHARS = 160
TASTE_VALUE_CHARS = 400
PROFILE_SUMMARY_CHARS = 1200
LONG_OPEN_DAYS = 21
STALE_PROFILE_DAYS = 90
WEEKLY_REVIEW_DAYS = 7
MAX_ITEMS = 5


def bootstrap() -> list[str]:
    """Create missing memory files and folders from templates/memory/. Never overwrites.

    Folder READMEs describe note formats; they stay in templates/ (the skills read
    them there) and are not copied, so the vault has no stale copies.
    """
    created = []
    if not TEMPLATES.is_dir():
        return created
    for src in sorted(TEMPLATES.rglob("*")):
        rel = src.relative_to(TEMPLATES)
        dest = MEMORY / rel
        if src.is_dir():
            dest.mkdir(parents=True, exist_ok=True)
        elif len(rel.parts) > 1 and src.name == "README.md":
            dest.parent.mkdir(parents=True, exist_ok=True)
        elif not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(src.read_bytes())
            created.append(str(dest.relative_to(ROOT)).replace("\\", "/"))
    return created


def read_file(path: Path) -> str:
    """Read a note; tolerate a BOM, CRLF line endings, and missing files."""
    try:
        return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    except FileNotFoundError:
        return ""


def read(name: str) -> str:
    return read_file(MEMORY / name)


def parse_date(value: str) -> dt.date | None:
    match = re.search(r"\d{4}-\d{2}-\d{2}", value or "")
    if not match:
        return None
    try:
        return dt.date.fromisoformat(match.group(0))
    except ValueError:
        return None


def section(text: str, heading: str) -> str:
    """Return the body of a '## heading' section."""
    pattern = rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)"
    match = re.search(pattern, text, flags=re.M | re.S)
    return match.group(1) if match else ""


def table_rows(body: str) -> list[dict[str, str]]:
    """Parse the first markdown table in body into dicts keyed by header."""
    lines = [l.strip() for l in body.splitlines() if l.strip().startswith("|")]
    if len(lines) < 2:
        return []

    def cells(line: str) -> list[str]:
        # Split on unescaped pipes so [[Note\|alias]] inside a cell survives.
        inner = line.strip().strip("|")
        return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", inner)]

    headers = cells(lines[0])
    rows = []
    for line in lines[2:]:
        values = cells(line)
        if not any(values):
            continue
        values += [""] * (len(headers) - len(values))
        rows.append(dict(zip(headers, values)))
    return rows


def frontmatter(text: str) -> dict[str, str]:
    """Parse simple 'key: value' YAML properties at the top of a note."""
    match = re.match(r"^---\s*\n(.*?)\n---\s*(\n|$)", text, flags=re.S)
    if not match:
        return {}
    props = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and key.strip() and not key.startswith(" "):
            props[key.strip()] = value.strip().strip('"').strip("'")
    return props


def bullets(body: str) -> dict[str, str]:
    """Parse '- Key: value' lines into a dict."""
    out = {}
    for match in re.finditer(r"^\s*-\s*([^:\n]+):[ \t]*(.*)$", body, flags=re.M):
        out[match.group(1).strip()] = match.group(2).strip()
    return out


def current_stage() -> str:
    return bullets(section(read("journey.md"), "Now")).get("Stage", "").strip().lower()


def journey_line() -> str:
    now = bullets(section(read("journey.md"), "Now"))
    if not now.get("Stage"):
        return ""
    parts = [f"stage {now['Stage']}"]
    for key in ("Focus", "Next step", "Last session"):
        if now.get(key):
            parts.append(f"{key.lower()}: {now[key]}")
    return "Journey: " + "; ".join(parts)


def profile_summary() -> str:
    """Filled profile lines only, shortened, so personalization is always in context."""
    profile = read("profile.md")
    # Taste first: it steers every suggestion and must survive the length cap,
    # wherever its section sits in an older profile.
    taste = re.search(r"^##[^\n]*Taste[^\n]*\n(.*?)(?=^##\s|\Z)", profile, flags=re.M | re.S)
    taste_lines = dict(bullets(taste.group(1))) if taste else {}
    ordered = dict(taste_lines)
    ordered.update({k: v for k, v in bullets(profile).items() if k not in ordered})
    parts = []
    for key, value in ordered.items():
        value = value.strip()
        if not value or key.lower().startswith("last confirmed"):
            continue
        limit = TASTE_VALUE_CHARS if key in taste_lines else PROFILE_VALUE_CHARS
        if len(value) > limit:
            value = value[: limit - 3].rstrip() + "..."
        parts.append(f"{key}: {value}")
    text = "; ".join(parts)
    if len(text) > PROFILE_SUMMARY_CHARS:
        text = text[: PROFILE_SUMMARY_CHARS - 3].rstrip() + "..."
    return text


def stage_moves(stage: str) -> str:
    """Moves for a stage, read from the journey table in AGENTS.md (single source)."""
    if not stage:
        return ""
    for row in table_rows(section(read_file(AGENTS), "The Journey")):
        if row.get("Stage", "").strip().lower() == stage:
            return row.get("Moves", "")
    return ""


def notes_with(folder_name: str, note_type: str, statuses: set[str]) -> list[tuple[str, str]]:
    """Return (note name, status) for notes of a type whose status is in statuses."""
    folder = MEMORY / folder_name
    if not folder.is_dir():
        return []
    found = []
    for note in sorted(folder.glob("*.md")):
        props = frontmatter(read_file(note))
        status = props.get("status", "").lower()
        if props.get("type") == note_type and status in statuses:
            found.append((note.stem, status))
    return found


def exploring_threads() -> list[str]:
    return [f"{name} ({status})" for name, status in notes_with("map", "thread", {"widening", "deepening"})]


def active_projects() -> list[str]:
    return [name for name, _ in notes_with("projects", "project", {"active"})]


def fmt(items: list[str]) -> str:
    shown = items[:MAX_ITEMS]
    extra = len(items) - len(shown)
    text = "; ".join(shown)
    return text + (f" (+{extra} more)" if extra > 0 else "")


def check(today: dt.date) -> list[str]:
    out: list[str] = []

    journey = journey_line()
    if journey:
        out.append(journey)
        moves = stage_moves(current_stage())
        if moves:
            out.append(f"Moves that fit this stage: {moves}. Offer sub-agents before calling them.")

    summary = profile_summary()
    if summary:
        out.append(f"Profile summary (memory/profile.md): {summary}")

    tracker = read("tracker.md")
    reviews = [
        r.get("Concept", "?")
        for r in table_rows(section(tracker, "Review Queue"))
        if (d := parse_date(r.get("Next Review", ""))) and d <= today
    ]
    if reviews:
        out.append(f"Reviews due ({len(reviews)}): {fmt(reviews)}")

    long_open = []
    first_commitment = None
    # "Recommendations" is the pre-1.0 name of the Commitments table.
    commitments = section(tracker, "Commitments") or section(tracker, "Recommendations")
    for r in table_rows(commitments):
        status = r.get("Status", "").lower()
        date = parse_date(r.get("Date", ""))
        if date and (first_commitment is None or date < first_commitment):
            first_commitment = date
        if status in {"open", "in progress"} and date and (today - date).days > LONG_OPEN_DAYS:
            name = r.get("Commitment") or r.get("Recommendation") or "?"
            long_open.append(f"{name} ({(today - date).days}d)")
    if long_open:
        out.append(f"Commitments open > {LONG_OPEN_DAYS} days ({len(long_open)}): {fmt(long_open)}")

    profile = read("profile.md")
    confirmed = re.findall(r"^##[ \t]+(.+?)[ \t]*\n\s*_Last confirmed:_[ \t]*(.*)$", profile, flags=re.M)
    filled = [v for v in bullets(profile).values() if v.strip()]
    if profile and confirmed and all(not parse_date(v) for _, v in confirmed):
        if filled:
            out.append("Profile has no Last confirmed dates: set them to today for the sections the user confirmed")
        else:
            out.append("Profile is empty: run Discovery before giving personal recommendations")
    else:
        stale = [
            name for name, value in confirmed
            if (d := parse_date(value)) and (today - d).days > STALE_PROFILE_DAYS
        ]
        if stale:
            out.append(f"Profile sections older than {STALE_PROFILE_DAYS} days: {fmt(stale)}")

    exploring = exploring_threads()
    if exploring:
        out.append(f"Exploration in progress ({len(exploring)}): {fmt(exploring)}")

    projects = active_projects()
    if projects:
        out.append(f"Active projects ({len(projects)}): {fmt(projects)}")

    review_dates = [
        d for r in table_rows(section(read("journey.md"), "Sessions"))
        if "review" in r.get("Goal", "").lower() and (d := parse_date(r.get("Date", "")))
    ]
    if first_commitment and (today - first_commitment).days > WEEKLY_REVIEW_DAYS:
        last = max(review_dates) if review_dates else None
        if last is None:
            out.append("No review recorded yet: suggest a weekly review")
        elif (today - last).days > WEEKLY_REVIEW_DAYS:
            out.append(f"Last review was {(today - last).days} days ago: suggest a weekly review")

    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    args = parser.parse_args()

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

    try:
        created = bootstrap()
        if created:
            print(f"[horizon-mentor] Created memory files from templates: {', '.join(created)}")
        items = check(args.today)
    except Exception as exc:  # never block a session because of this script
        print(f"[horizon-mentor] due.py failed: {exc}")
        return 0

    if items:
        print(f"[horizon-mentor] Status as of {args.today.isoformat()}:")
        for item in items:
            print(f"- {item}")
        print("Open with where you left off in one or two lines; mention due items briefly; do not start a full review unless the user wants one.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
