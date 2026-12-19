#!/usr/bin/env python3
"""Run Horizon Mentor eval cases with Claude Code in headless mode.

For each case in evals/cases.md this script:
  1. copies the repository to a temporary folder, so evals never touch real memory,
  2. replaces its memory/ with the empty templates in templates/memory/,
  3. sends the prompt to `claude -p --output-format stream-json --verbose` via stdin,
  4. records which skills and sub-agents were invoked and compares them with the
     case's expected route,
  5. saves the response for manual scoring under evals/results/<timestamp>/.

Standard library only. Examples:
    python scripts/run_evals.py
    python scripts/run_evals.py --cases HM-2 RT-3 QM-1
    python scripts/run_evals.py --list
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASES_FILE = ROOT / "evals" / "cases.md"
FIXTURE_MEMORY = ROOT / "templates" / "memory"
FIXTURES_DIR = ROOT / "evals" / "fixtures"
RESULTS_DIR = ROOT / "evals" / "results"

DEFAULT_ALLOWED_TOOLS = [
    "Read", "Grep", "Glob", "WebSearch", "WebFetch",
    "Skill", "Task", "Agent", "Edit", "Write",
]
SKILL_TOOLS = {"Skill"}
AGENT_TOOLS = {"Task", "Agent"}


@dataclass
class Case:
    id: str
    title: str
    prompt: str
    route: set[str]
    alternatives: list[set[str]]
    expected: str
    fail_signs: str
    forbid: set[str] = field(default_factory=set)
    memory: str = ""
    manual: bool = False


@dataclass
class RunResult:
    observed: set[str] = field(default_factory=set)
    response: str = ""
    cost_usd: float | None = None
    duration_s: float | None = None
    error: str = ""


def field_value(block: str, name: str) -> str:
    match = re.search(rf"^-\s+\*\*{re.escape(name)}:\*\*\s*(.+)$", block, flags=re.M)
    return match.group(1).strip() if match else ""


def parse_cases(text: str) -> list[Case]:
    cases = []
    parts = re.split(r"^###\s+", text, flags=re.M)[1:]
    for part in parts:
        header, _, body = part.partition("\n")
        match = re.match(r"([A-Z]+-\d+):\s*(.*)", header.strip())
        if not match:
            continue
        raw_prompt = field_value(body, "Prompt")
        route_text = field_value(body, "Route").strip("`")
        manual = route_text.lower() == "manual" or not raw_prompt.startswith('"')
        prompt = raw_prompt.strip().strip('"')
        options: list[set[str]] = []
        if not manual:
            for option in route_text.split("|"):
                option = option.strip().strip("`")
                if option.lower() == "none":
                    options.append(set())
                else:
                    options.append({r.strip().strip("`") for r in option.split(",") if r.strip()})
        cases.append(Case(
            id=match.group(1),
            title=match.group(2),
            prompt=prompt,
            route=options[0] if options else set(),
            alternatives=options,
            expected=field_value(body, "Expected"),
            forbid={r.strip().strip("`") for r in field_value(body, "Forbid").split(",") if r.strip()},
            memory=field_value(body, "Memory").strip("`"),
            fail_signs=field_value(body, "Fail signs"),
            manual=manual,
        ))
    return cases


def parse_stream(lines: list[str]) -> RunResult:
    result = RunResult()
    for line in lines:
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "assistant":
            for block in event.get("message", {}).get("content", []) or []:
                if block.get("type") != "tool_use":
                    continue
                name = block.get("name", "")
                data = block.get("input", {}) or {}
                if name in SKILL_TOOLS:
                    skill = data.get("skill") or data.get("name") or data.get("command") or ""
                    if skill:
                        result.observed.add(str(skill).lstrip("/").split(":")[-1])
                elif name in AGENT_TOOLS:
                    agent = data.get("subagent_type") or data.get("agent") or ""
                    if agent:
                        result.observed.add(str(agent))
        elif event.get("type") == "result":
            result.response = event.get("result", "") or ""
            result.cost_usd = event.get("total_cost_usd")
            if event.get("duration_ms") is not None:
                result.duration_s = round(event["duration_ms"] / 1000, 1)
            if event.get("is_error"):
                result.error = event.get("subtype", "error")
    return result


def copy_repo(dest: Path, memory: str = "") -> Path:
    target = dest / "horizon-mentor"
    # Never copy private data into the eval workspace: the user's memory (which may
    # be a link to an Obsidian vault), Obsidian settings, exported sessions, results.
    anywhere = shutil.ignore_patterns(".git", "results", "__pycache__", "node_modules", ".obsidian")
    at_root = shutil.ignore_patterns("memory", "[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-*.txt")

    def ignore(folder: str, names: list[str]) -> set[str]:
        skipped = set(anywhere(folder, names))
        if Path(folder).resolve() == ROOT.resolve():
            skipped |= set(at_root(folder, names))
        return skipped

    shutil.copytree(ROOT, target, ignore=ignore)
    # Evals run against the empty templates, so results stay comparable as the
    # real profile fills up. The SessionStart hook bootstraps memory/ from them.
    if FIXTURE_MEMORY.is_dir():
        shutil.copytree(FIXTURE_MEMORY, target / "memory",
                        ignore=shutil.ignore_patterns("README.md"))
    # A case can start from a fictional user the mentor already knows.
    if memory:
        fixture = FIXTURES_DIR / memory
        if not fixture.is_dir():
            raise FileNotFoundError(f"Unknown memory fixture: {memory}")
        shutil.copytree(fixture, target / "memory", dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("README.md"))
    return target


def run_case(case: Case, claude: str, allowed: list[str], timeout: int, max_turns: int) -> RunResult:
    with tempfile.TemporaryDirectory(prefix="hm-eval-") as tmp:
        workdir = copy_repo(Path(tmp), case.memory)
        # The prompt goes through stdin, not argv: on Windows, claude may be a
        # .cmd wrapper, and cmd.exe mangles quotes and special characters.
        cmd = [
            claude, "-p",
            "--output-format", "stream-json", "--verbose",
            "--allowedTools", ",".join(allowed),
            "--max-turns", str(max_turns),
        ]
        try:
            proc = subprocess.run(
                cmd, cwd=workdir, input=case.prompt, capture_output=True, text=True,
                encoding="utf-8", errors="replace", timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            return RunResult(error=f"timeout after {timeout}s")
        result = parse_stream(proc.stdout.splitlines())
        if proc.returncode != 0 and not result.error:
            result.error = f"exit {proc.returncode}: {proc.stderr.strip()[:300]}"
        return result


def route_status(case: Case, result: RunResult) -> str:
    """pass: exactly an expected route. Anything else fails, including extra calls."""
    if result.error:
        return "error"
    if case.forbid & result.observed:
        return "fail (forbidden: " + ", ".join(sorted(case.forbid & result.observed)) + ")"
    options = case.alternatives or [case.route]
    if any(option == result.observed for option in options):
        return "pass"
    if any(option and option <= result.observed for option in options):
        return "fail (extra calls)"
    return "fail"


def write_case_file(folder: Path, case: Case, result: RunResult, status: str) -> None:
    observed = ", ".join(sorted(result.observed)) or "none"
    expected_route = " | ".join(", ".join(sorted(o)) or "none" for o in case.alternatives)
    text = f"""# {case.id}: {case.title}

- **Prompt:** {case.prompt}
- **Expected route:** {expected_route}
- **Forbidden:** {", ".join(sorted(case.forbid)) or "-"}
- **Memory:** {case.memory or "empty templates"}
- **Observed route:** {observed}
- **Routing:** {status}
- **Cost (USD):** {result.cost_usd}
- **Duration (s):** {result.duration_s}
- **Error:** {result.error or "-"}

## Expected Behavior

{case.expected}

## Fail Signs

{case.fail_signs}

## Response

{result.response}

## Manual Score

- Format (yes / partial / no):
- Rules (violations):
- Usefulness (1-5):
"""
    (folder / f"{case.id}.md").write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cases", nargs="*", help="Case IDs to run (default: all automatic cases)")
    parser.add_argument("--list", action="store_true", help="List parsed cases and exit")
    parser.add_argument("--claude", default="claude", help="Claude Code executable")
    parser.add_argument("--timeout", type=int, default=600, help="Seconds per case")
    parser.add_argument("--max-turns", type=int, default=20, help="Agentic turns per case, to cap cost")
    parser.add_argument("--allowed-tools", nargs="*", default=DEFAULT_ALLOWED_TOOLS)
    args = parser.parse_args()

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

    cases = parse_cases(CASES_FILE.read_text(encoding="utf-8"))
    if args.list:
        for c in cases:
            route = "manual" if c.manual else " | ".join(", ".join(sorted(o)) or "none" for o in c.alternatives)
            print(f"{c.id:6} {route:40} {c.title}")
        return 0

    selected = [c for c in cases if not c.manual]
    if args.cases:
        wanted = set(args.cases)
        selected = [c for c in cases if c.id in wanted]
        missing = wanted - {c.id for c in selected}
        if missing:
            print(f"Unknown case IDs: {', '.join(sorted(missing))}")
            return 2

    claude = shutil.which(args.claude)
    if not claude:
        print(f"Claude Code executable not found: {args.claude}")
        return 2

    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    folder = RESULTS_DIR / stamp
    folder.mkdir(parents=True, exist_ok=True)

    rows = []
    for case in selected:
        if case.manual:
            print(f"{case.id}: manual case, skipped (needs a prior conversation)")
            continue
        print(f"{case.id}: running...", flush=True)
        result = run_case(case, claude, args.allowed_tools, args.timeout, args.max_turns)
        status = route_status(case, result)
        write_case_file(folder, case, result, status)
        rows.append((case, result, status))
        print(f"{case.id}: {status} (observed: {', '.join(sorted(result.observed)) or 'none'})")

    summary = ["# Eval Run " + stamp, "",
               "| ID | Expected route | Observed route | Routing | Cost (USD) | Format | Rules | Usefulness |",
               "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for case, result, status in rows:
        summary.append(
            f"| {case.id} | {' / '.join(', '.join(sorted(o)) or 'none' for o in case.alternatives)} | "
            f"{', '.join(sorted(result.observed)) or 'none'} | {status} | {result.cost_usd} | | | |"
        )
    passed = sum(1 for _, _, s in rows if s == "pass")
    total_cost = sum(r.cost_usd or 0 for _, r, _ in rows)
    summary += ["", f"Routing: {passed}/{len(rows)} passed. Total cost: ${total_cost:.2f}."]
    (folder / "summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print(f"\nRouting: {passed}/{len(rows)} passed. Total cost: ${total_cost:.2f}. Results: {folder}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
