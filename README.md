# 🧭 Horizon Mentor

[![CI](../../actions/workflows/ci.yml/badge.svg)](../../actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Built for Claude Code](https://img.shields.io/badge/built%20for-Claude%20Code-d97757.svg)](https://docs.claude.com/en/docs/claude-code/overview)

A personal mentor for Claude Code that explores your interests with you, including fields you did not know would interest you, remembers your taste, and helps you turn what you love into things you learn, make, and share.

> 🌱 Learn broadly. 🧠 Think deeply. 🛠️ Build continuously.

## ⚙️ How It Works

The mentor walks alongside you instead of handing you reports. It knows where you are on your journey, opens each session with where you left off, and agrees on the next step with you:

```text
discovery → map → widen → deepen → converge → go deep → build → review
```

- **Explore before recommending.** A broad question gets a map of your interests and a question, not a list of courses. Doors into adjacent and unexpected fields come next; you choose what to pursue.
- **Your taste is the compass.** It asks for the works you love before suggesting anything, remembers what leaves you cold, and prefers free, niche, and lesser-known gems over bestsellers.
- **Surprise on request.** Skills are methods it uses inside the conversation. In every exploring step it offers `muse` (unexpected angles) and `researcher` (verified new finds), and always opens at least one door into a field you never mentioned; sub-agents run only when you accept.
- **Memory on your machine.** Plain Markdown in `memory/`, which also works as an Obsidian vault with a graph of your interests, favorite works, and projects.

See [`docs/example-session.md`](docs/example-session.md) for a first session, [`docs/memory.md`](docs/memory.md) for what is stored, and [`docs/architecture.md`](docs/architecture.md) for the design.

## 🚀 Getting Started

### 📋 Requirements

- [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) 2.1.271 or later
- A capable model: the project sets Sonnet in `.claude/settings.json`. Smaller models (Haiku, or low effort settings) give generic answers and skip writing memory; switch with `/model` only for quick questions.
- Python 3.10 or later on PATH as `python3` or `python` (standard library only)

### 👋 First Session

```bash
git clone https://github.com/serenayulas/horizon-mentor.git
cd horizon-mentor
claude
```

Always start Claude Code from the repository root, not from inside `memory/`. Say anything, for example "Let's explore my interests." On the first session a hook creates `memory/` from `templates/memory/` and the mentor starts with a few questions about you. Explorations can span many sessions; it always picks up where you left off.

To check the setup without Claude, run `python3 scripts/due.py`: it creates the memory notes and reports that the profile is empty.

### 🟣 Obsidian (Optional)

In Obsidian, choose **Open folder as vault** and select the `memory` folder (not the repository root). Start from `home`, and open the graph with `Ctrl+G` (`Cmd+G` on macOS); notes are colored by type. No plugins are needed. Details: [`docs/memory.md`](docs/memory.md).

To keep the vault somewhere else, move `memory/` there and link it back:

```bash
ln -s "/path/to/vault" memory                 # macOS / Linux
```

```bat
mklink /J memory "D:\path\to\vault"           :: Windows, no admin needed
```

## 💬 Everyday Use

The mentor answers in the language you write in.

| You say | What happens |
| --- | --- |
| 🗺️ "What should I learn or build?" | `explore`: map, widen, deepen, then you choose |
| 🎯 "I want to learn X" | An offer to have `researcher` build a free, curated path, then `learning-science` |
| 📄 "I just read this paper" | `reading-digest`: notes in the source's note, recall questions |
| ❓ "Quiz me on X" | `learning-science` teach-back |
| 💡 "Will this idea work?" | `experiment-design`; a `red-teamer` critique is offered once you commit |
| 🎨 "Show me a crazy angle on X" | An offer to bring in `muse` |
| 📅 "Let's do a weekly review" | `review` |
| 💾 `/save` | Sweeps the session and writes anything the mentor missed to memory |

## 🧩 Components

| Component | Type | Purpose |
| --- | --- | --- |
| 🗺️ `explore` | Skill | Explore interests together: map, widen, deepen, converge, then go deep on your choice |
| ♟️ `strategic-thinking` | Skill | Analyze a situation with mental models, or decide between options |
| 📖 `reading-digest` | Skill | Turn reading into notes and recall questions; three-pass paper reading |
| 🧠 `learning-science` | Skill | Study plans, spaced reviews, teach-back |
| 🏗️ `project-builder` | Skill | A few fitting project candidates, a full plan for the one you pick, and sharing it when done |
| 🧪 `experiment-design` | Skill | Small, time-boxed tests of ideas with thresholds set in advance |
| 🔁 `review` | Skill | Weekly and monthly reviews of commitments, projects, threads, and your profile |
| 💾 `save` | Skill (you run it) | `/save` writes what the mentor missed |
| 🔎 `researcher` | Sub-agent | Curated, verified resources anchored to your taste |
| 🎨 `muse` | Sub-agent | Wild analogies, inverted constraints, strange-but-real connections |
| 🥊 `red-teamer` | Sub-agent | Independent critique of a plan you chose |
| ⏰ Hooks | Scripts | `scripts/due.py` at session start (where you left off, moves for your stage, profile summary, what is due); a one-line save check on every message |

## 💸 Token Usage

- **Every session** loads `AGENTS.md` (about 2,000 tokens), a short profile summary (a few hundred), and the one-line descriptions of skills and sub-agents. Skill bodies load only when used; each message adds a save check of about 50 tokens.
- **Sub-agents** cost more per call, so each has a turn limit (`maxTurns`) and starts without `CLAUDE.md` (`omitClaudeMd`). To lower costs further, add `model: sonnet` or `model: haiku` to a sub-agent in `.claude/agents/`.
- **Evals** are the biggest cost: each case is a full session.

## ✅ Testing and Evaluation

```bash
python3 -m unittest discover tests            # unit tests, no Claude needed; run in CI on every push
python3 scripts/run_evals.py --list           # eval cases and expected routes
python3 scripts/run_evals.py --cases EX-1     # run selected cases (uses your Claude usage)
```

Each eval runs in a temporary copy of the repository that never contains your memory or exported sessions. It starts from empty memory, or, for cases marked `Memory: explorer`, from a fictional user in `evals/fixtures/` so the mentor has someone to personalize for. A case passes only if the skills and sub-agents used match the expected route exactly; extra or forbidden calls fail. Responses are saved in `evals/results/` for manual scoring.

## 🤝 Using with Other Agents

The skills use the open Agent Skills format, so other tools can use them: OpenCode reads `AGENTS.md` and `.claude/skills/`; Codex reads `AGENTS.md` and `.agents/skills/` (copy or link the skills there). Sub-agents and hooks are Claude Code features; elsewhere, run `python3 scripts/due.py` at the start of a session.

## 🔒 Privacy

- `memory/`, Obsidian settings in the repository root, and exported sessions are git-ignored: personal data never leaves your machine through this repository.
- Never store passwords, keys, or sensitive personal data in memory.

## 📜 License

[MIT](LICENSE)
