"""Tests for the scripts and repository structure. Standard library only:

    python -m unittest discover tests
"""

from __future__ import annotations

import datetime as dt
import importlib.util
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TODAY = dt.date(2026, 12, 19)
MEMORY_FILES = [
    "home.md", "profile.md", "journey.md", "tracker.md",
]
MEMORY_FOLDERS = ["map", "works", "projects", "concepts", "sources"]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # dataclasses need the module registered
    spec.loader.exec_module(module)
    return module


class DueTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="hm-test-"))
        shutil.copytree(REPO / "scripts", self.tmp / "scripts")
        shutil.copytree(REPO / "templates", self.tmp / "templates")
        shutil.copy(REPO / "AGENTS.md", self.tmp / "AGENTS.md")
        self.due = load("due", self.tmp / "scripts" / "due.py")
        self.memory = self.tmp / "memory"
        self.due.bootstrap()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, name: str, text: str, encoding: str = "utf-8") -> None:
        path = self.memory / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding=encoding)

    def edit(self, name: str, old: str, new: str) -> None:
        path = self.memory / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def text(self) -> str:
        return "\n".join(self.due.check(TODAY))

    # Bootstrap

    def test_bootstrap_creates_notes_and_folders_but_not_format_readmes(self):
        for name in MEMORY_FILES:
            self.assertTrue((self.memory / name).is_file(), name)
        for folder in MEMORY_FOLDERS:
            self.assertTrue((self.memory / folder).is_dir(), folder)
            self.assertFalse((self.memory / folder / "README.md").exists(), folder)
            self.assertTrue((REPO / "templates" / "memory" / folder / "README.md").is_file(), folder)

    def test_bootstrap_is_idempotent_and_never_overwrites(self):
        self.write("profile.md", "mine")
        self.assertEqual(self.due.bootstrap(), [])
        self.assertEqual((self.memory / "profile.md").read_text(encoding="utf-8"), "mine")

    # Profile

    def test_empty_profile_asks_for_discovery(self):
        self.assertEqual(self.due.check(TODAY), ["Profile is empty: run Discovery before giving personal recommendations"])

    def test_filled_profile_without_dates_is_not_empty(self):
        self.edit("profile.md", "- Main interests:", "- Main interests: photography, astronomy")
        text = self.text()
        self.assertNotIn("Profile is empty", text)
        self.assertIn("no Last confirmed dates", text)

    def test_profile_summary_has_only_filled_lines(self):
        self.edit("profile.md", "- Main interests:", "- Main interests: photography, astronomy")
        self.edit("profile.md", "- Leaves cold or dislikes:", "- Leaves cold or dislikes: chaotic surreal animation")
        summary = self.due.profile_summary()
        self.assertIn("Main interests: photography, astronomy", summary)
        self.assertIn("Leaves cold or dislikes: chaotic surreal animation", summary)
        self.assertNotIn("Hobbies", summary)
        self.assertIn("Profile summary (memory/profile.md):", self.text())

    def test_profile_summary_is_capped(self):
        self.edit("profile.md", "- Main interests:", "- Main interests: " + "x" * 500)
        summary = self.due.profile_summary()
        self.assertLessEqual(len(summary), self.due.PROFILE_SUMMARY_CHARS)
        self.assertTrue(summary.endswith("..."))

    def test_taste_comes_first_even_at_the_end_of_an_old_profile(self):
        self.edit("profile.md", "- Main interests:", "- Main interests: " + "x" * 2000)
        self.edit("profile.md", "- Loves (works, creators, styles):", "- Loves (works, creators, styles): Yume Nikki")
        summary = self.due.profile_summary()
        self.assertTrue(summary.startswith("Loves (works, creators, styles): Yume Nikki"))

    def test_profile_template_has_taste_section(self):
        text = (REPO / "templates" / "memory" / "profile.md").read_text(encoding="utf-8")
        self.assertIn("Taste", text)
        self.assertIn("- Loves (works, creators, styles):", text)

    def test_stale_profile_sections(self):
        self.edit("profile.md", "_Last confirmed:_\n\n- Main interests:", "_Last confirmed:_ 2026-01-01\n\n- Main interests: x")
        self.assertIn("Profile sections older than 90 days: 1. Interests and Curiosity", self.text())

    # Journey, stage moves, map, projects

    def set_stage(self, stage: str) -> None:
        self.edit("journey.md", "- Stage:\n- Focus:\n- Next step:\n",
                  f"- Stage: {stage}\n- Focus: [[Film simulation]]\n- Next step: compare one roll\n")

    def test_journey_and_stage_moves_come_from_agents_md(self):
        self.set_stage("widen")
        text = self.text()
        self.assertIn("Journey: stage widen; focus: [[Film simulation]]; next step: compare one roll", text)
        self.assertIn("Moves that fit this stage: explore; offer muse (doors) or researcher (taste)", text)

    def test_every_stage_in_journey_template_has_moves(self):
        template = (REPO / "templates" / "memory" / "journey.md").read_text(encoding="utf-8")
        stages = re.search(r"Stages: (.+)\.", template).group(1)
        for stage in re.findall(r"`([^`]+)`", stages):
            self.assertTrue(self.due.stage_moves(stage), stage)

    def test_threads_and_projects(self):
        thread = '---\ntype: thread\nstatus: {}\ncluster: "[[Image]]"\n---\n\n# T\n'
        self.write("map/Film simulation.md", thread.format("deepening"))
        self.write("map/Sonification.md", thread.format("parked"))
        self.write("map/Image.md", "---\ntype: cluster\n---\n\n# Image\n")
        project = "---\ntype: project\nstatus: {}\n---\n\n# P\n"
        self.write("projects/Roll vs simulation.md", project.format("active"))
        self.write("projects/Old zine.md", project.format("done"))
        text = self.text()
        self.assertIn("Exploration in progress (1): Film simulation (deepening)", text)
        self.assertIn("Active projects (1): Roll vs simulation", text)

    def test_note_with_bom_and_crlf_is_read(self):
        self.write("map/Bom.md", "---\r\ntype: thread\r\nstatus: widening\r\n---\r\n", encoding="utf-8-sig")
        self.assertEqual(self.due.exploring_threads(), ["Bom (widening)"])

    # Tracker and reviews

    def test_tracker_items(self):
        header = "| --- | --- | --- | --- | --- | --- |\n"
        self.edit("tracker.md", header, header + "| C-001 | 2026-11-01 | [[Roll vs simulation\\|Roll test]] | project-builder | open | |\n")
        review = "| --- | --- | --- | --- | --- |\n"
        self.edit("tracker.md", review, review + "| [[Entropy]] | LS | 2026-12-18 | 3 | easy |\n")
        text = self.text()
        self.assertIn("Reviews due (1): [[Entropy]]", text)
        self.assertIn("Commitments open > 21 days (1): [[Roll vs simulation|Roll test]] (48d)", text)
        self.assertIn("No review recorded yet", text)

    def test_legacy_recommendations_table_still_read(self):
        self.write("tracker.md", "## Recommendations\n\n| ID | Date | Recommendation | Source | Status | Outcome / Reason |\n"
                   "| --- | --- | --- | --- | --- | --- |\n| R-001 | 2026-11-01 | Old idea | muse | open | |\n")
        self.assertIn("Old idea (48d)", self.text())

    def test_last_review_is_read_from_journey_sessions(self):
        header = "| --- | --- | --- | --- | --- | --- |\n"
        self.edit("tracker.md", header, header + "| C-001 | 2026-11-01 | Thing | user | open | |\n")
        sessions = "| --- | --- | --- | --- |\n"
        self.edit("journey.md", sessions, sessions + "| 2026-12-16 | Weekly review | Done | Focus on X |\n")
        self.assertNotIn("review", self.text().lower())
        self.edit("journey.md", "| 2026-12-16 | Weekly review |", "| 2026-12-01 | Weekly review |")
        self.assertIn("Last review was 18 days ago", self.text())

    def test_removed_notes_are_not_shipped(self):
        for name in ["decisions.md", "inbox.md", "log.md"]:
            self.assertFalse((REPO / "templates" / "memory" / name).exists(), name)
        self.assertFalse((REPO / "scheduled").exists())

    def test_no_review_nag_in_first_week(self):
        header = "| --- | --- | --- | --- | --- | --- |\n"
        self.edit("tracker.md", header, header + "| C-001 | 2026-12-18 | Thing | user | open | |\n")
        self.assertNotIn("review", self.text().lower().replace("reviews due", ""))

    def test_format_readmes_have_no_frontmatter(self):
        for folder in MEMORY_FOLDERS:
            text = (REPO / "templates" / "memory" / folder / "README.md").read_text(encoding="utf-8")
            self.assertEqual(self.due.frontmatter(text), {}, folder)

    def test_obsidian_graph_colors_are_shipped(self):
        graph = json.loads((REPO / "templates" / "memory" / ".obsidian" / "graph.json").read_text(encoding="utf-8"))
        queries = [g["query"] for g in graph["colorGroups"]]
        self.assertIn("[type:theme]", queries)
        self.assertIn("path:works", queries)
        for folder in MEMORY_FOLDERS:
            self.assertIn(f"path:{folder}", queries)
        self.assertTrue((self.memory / ".obsidian" / "graph.json").is_file())

    def test_canvas_example_is_valid_json(self):
        text = (REPO / "templates" / "memory" / "map" / "README.md").read_text(encoding="utf-8")
        canvas = json.loads(re.search(r"```json\n(.*?)```", text, flags=re.S).group(1))
        ids = {n["id"] for n in canvas["nodes"]}
        for edge in canvas["edges"]:
            self.assertIn(edge["fromNode"], ids)
            self.assertIn(edge["toNode"], ids)


class EvalsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ev = load("run_evals", REPO / "scripts" / "run_evals.py")
        cls.cases = cls.ev.parse_cases((REPO / "evals" / "cases.md").read_text(encoding="utf-8"))

    def test_cases_parse_and_route_to_real_components(self):
        self.assertGreater(len(self.cases), 20)
        self.assertEqual(len({c.id for c in self.cases}), len(self.cases), "duplicate case IDs")
        known = {p.name for p in (REPO / ".claude" / "skills").iterdir() if p.is_dir()}
        known |= {p.stem for p in (REPO / ".claude" / "agents").glob("*.md")}
        for case in self.cases:
            for option in case.alternatives:
                self.assertFalse(option - known, f"{case.id} routes to unknown {option - known}")
            self.assertFalse(case.forbid - known, f"{case.id} forbids unknown {case.forbid - known}")

    def test_route_status(self):
        case = next(c for c in self.cases if c.id == "EX-1")
        Run = self.ev.RunResult
        self.assertEqual(self.ev.route_status(case, Run(observed={"explore"})), "pass")
        self.assertTrue(self.ev.route_status(case, Run(observed={"explore", "researcher"})).startswith("fail (forbidden"))
        self.assertEqual(self.ev.route_status(case, Run(observed={"explore", "review"})), "fail (extra calls)")
        self.assertEqual(self.ev.route_status(case, Run(observed=set())), "fail")

    def test_parse_stream(self):
        lines = [
            json.dumps({"type": "assistant", "message": {"content": [
                {"type": "tool_use", "name": "Skill", "input": {"skill": "explore"}},
                {"type": "tool_use", "name": "Agent", "input": {"subagent_type": "muse"}},
            ]}}),
            json.dumps({"type": "result", "result": "ok", "total_cost_usd": 0.1, "duration_ms": 1500}),
        ]
        result = self.ev.parse_stream(lines)
        self.assertEqual(result.observed, {"explore", "muse"})
        self.assertEqual(result.duration_s, 1.5)

    def test_fixture_cases_have_fixtures_and_fixture_is_loaded(self):
        for case in self.cases:
            if case.memory:
                self.assertTrue((REPO / "evals" / "fixtures" / case.memory).is_dir(), case.id)
        with tempfile.TemporaryDirectory() as out:
            target = self.ev.copy_repo(Path(out), "explorer")
            profile = (target / "memory" / "profile.md").read_text(encoding="utf-8")
            self.assertIn("film photography", profile)
            self.assertTrue((target / "memory" / "works" / "Outer Wilds.md").is_file())
            self.assertFalse((target / "memory" / "README.md").exists())
            self.assertTrue((target / "memory" / "tracker.md").is_file(), "templates still fill the rest")

    def test_fixture_profile_is_not_empty_for_due(self):
        with tempfile.TemporaryDirectory() as out:
            target = self.ev.copy_repo(Path(out), "explorer")
            due = load("due_fixture", target / "scripts" / "due.py")
            text = "\n".join(due.check(dt.date(2026, 3, 2)))
            self.assertNotIn("Profile is empty", text)
            self.assertIn("Journey: stage map", text)
            self.assertIn("The Left Hand of Darkness", text)

    def test_eval_workspace_excludes_private_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp) / "repo"
            shutil.copytree(REPO / "scripts", fake / "scripts")
            shutil.copytree(REPO / "templates", fake / "templates")
            (fake / "memory").mkdir()
            (fake / "memory" / "profile.md").write_text("PRIVATE", encoding="utf-8")
            (fake / ".obsidian").mkdir()
            (fake / "2026-12-19-120000-session.txt").write_text("PRIVATE", encoding="utf-8")
            ev = load("run_evals_fake", fake / "scripts" / "run_evals.py")
            with tempfile.TemporaryDirectory() as out:
                target = ev.copy_repo(Path(out))
                self.assertFalse((target / ".obsidian").exists())
                self.assertFalse(list(target.glob("2026-*.txt")))
                self.assertNotIn("PRIVATE", (target / "memory" / "profile.md").read_text(encoding="utf-8"))
                self.assertTrue((target / "templates" / "memory" / "projects" / "README.md").is_file())


class ComponentsTest(unittest.TestCase):
    def test_skill_frontmatter(self):
        for skill in (REPO / ".claude" / "skills").glob("*/SKILL.md"):
            head = skill.read_text(encoding="utf-8").split("---")[1]
            self.assertIn(f"name: {skill.parent.name}\n", head, skill)
            self.assertIn("\ndescription: ", head, skill)

    def test_agent_frontmatter(self):
        for agent in (REPO / ".claude" / "agents").glob("*.md"):
            head = agent.read_text(encoding="utf-8").split("---")[1]
            self.assertIn(f"name: {agent.stem}\n", head, agent)
            self.assertRegex(head, r"\nmaxTurns: \d+\n", f"{agent}: set maxTurns to cap cost")
            self.assertIn("omitClaudeMd: true", head, agent)
            self.assertIn("accepted the mentor's offer", head, f"{agent}: description must require an offer")

    def test_hooks(self):
        hooks = json.loads((REPO / ".claude" / "settings.json").read_text(encoding="utf-8"))["hooks"]
        self.assertIn("due.py", hooks["SessionStart"][0]["hooks"][0]["command"])
        reminder = hooks["UserPromptSubmit"][0]["hooks"][0]["command"]
        self.assertIn("memory/", reminder)
        self.assertLess(len(reminder), 500, "keep the per-message reminder short")

    def test_project_pins_a_capable_model(self):
        settings = json.loads((REPO / ".claude" / "settings.json").read_text(encoding="utf-8"))
        self.assertIn(settings.get("model"), {"sonnet", "opus"})

    def test_save_skill_is_user_only(self):
        head = (REPO / ".claude" / "skills" / "save" / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
        self.assertIn("disable-model-invocation: true", head)

    def test_skills_reference_formats_in_templates(self):
        for skill in (REPO / ".claude" / "skills").glob("*/SKILL.md"):
            text = skill.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"(?<!templates/)memory/[a-z]+/README\.md", skill)


if __name__ == "__main__":
    unittest.main()
