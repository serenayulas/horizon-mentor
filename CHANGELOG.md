# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.0.0] - 2026-12-19

First public release.

### Added

- Mentor persona in the main Claude Code session (`CLAUDE.md` imports `AGENTS.md`) that guides the user along a journey (discovery, map, widen, deepen, converge, go deep, build, review). The journey table in `AGENTS.md` is the single routing table.
- Personalized suggestions: the mentor asks for your own references first, shows examples only when you ask or when they match your taste (and says why), and remembers what you love and dislike in a Taste section of the profile.
- Discovery of the unknown: every set of doors includes one from a field the user never mentioned, every exploring step offers `muse` and `researcher`, and new broad topics become threads instead of generic lists. The project pins Sonnet in `.claude/settings.json`.
- Reliable saving: a trigger table in `AGENTS.md`, a one-line save check on every message (`UserPromptSubmit` hook), and `/save` as a safety net.
- Session loop: opens with where you left off, agrees on the session goal, walks one step at a time, saves the journey after every meaningful step, and offers sub-agents instead of calling them unasked.
- Eight skills: `explore` (map, widen, deepen, converge, go deep on the chosen direction), `strategic-thinking` (analyze and decide), `reading-digest`, `learning-science` (with teach-back), `project-builder` (including sharing finished work), `experiment-design`, `review`, and the user-run `save` (`/save` sweeps the session into memory).
- Three sub-agents, each run only when the user asks or accepts an offer: `researcher` (curated free, open, and niche resources in taste or deep-path mode), `red-teamer` (critique of plans the user chose), and `muse` (divergent, right-brain ideas).
- Local Markdown memory that doubles as an Obsidian vault: home, profile, journey, an interest map of linked cluster, theme, and thread notes (with an optional Canvas mind map), one note per work you love, and one per project, concept, and source actually worked on, plus a tracker of commitments. Created on first run from `templates/memory/` and kept out of git. Ships graph color groups by note type, and `docs/memory.md` explains what is stored and how to read the graph.
- SessionStart hook (`scripts/due.py`) that shows the journey state, the moves that fit the current stage, a short profile summary, due reviews, explorations in progress, active projects, stale profile sections, and long-open commitments.
- Eval runner (`scripts/run_evals.py`) and 32 eval cases. A case passes only on an exact route match; extra or forbidden calls fail. Cases can start from a fictional user (`evals/fixtures/explorer/`) so personalization is actually tested. The eval workspace never contains private files.
- Unit tests and a GitHub Actions workflow for Linux, macOS, and Windows.
- Cost controls: `maxTurns` and `omitClaudeMd` on every sub-agent (Claude Code 2.1.271 or later); `--max-turns` and a total cost line in the eval runner.

[Unreleased]: ../../compare/v1.0.0...HEAD
[1.0.0]: ../../releases/tag/v1.0.0
