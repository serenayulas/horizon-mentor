# Horizon Mentor Architecture

This document records the design decisions and the reasoning behind them.

## Design Rule

Decide where each capability runs by **how it must run**, not by how many components exist.

| Type | Use when | In this system |
| --- | --- | --- |
| Main session | Anything that converses with the user | Mentor persona, journey, Discovery, teach-back, review |
| Skill | A method loaded into the main conversation without breaking it | Exploring, thinking, reading, learning, projects, experiments, sharing |
| Sub-agent | Independence matters, or the work consumes a lot of context; returns one report | Research, red team, creative divergence |
| Hook / script | Mechanical, deterministic work that needs no model | Journey state, stage moves, and due items at session start |

The mentor is not a sub-agent: a sub-agent runs in its own context and returns a single report, so it cannot hold a conversation. The persona lives in the main session (`CLAUDE.md` imports `AGENTS.md`).

The number of skills is not the main risk: Claude keeps only each skill's short description in context and loads the body on demand. The risk is overlapping descriptions that cause wrong routing, so every skill and sub-agent has a trigger clearly distinct from the others.

## Components

```text
MAIN SESSION: Horizon Mentor (CLAUDE.md -> AGENTS.md)
  Guides the user along the journey, chooses moves, and is the only writer to memory/
  │
  ├── SKILLS (main context)
  │   ├── explore               map / widen / deepen / converge / go deep
  │   ├── strategic-thinking    modes: analyze / decide
  │   ├── reading-digest        writes into the source's note
  │   ├── learning-science      includes teach-back mode
  │   ├── project-builder       includes sharing finished work
  │   ├── experiment-design
  │   ├── review
  │   └── save                  user-run (/save): sweeps the session into memory
  │
  ├── SUB-AGENTS (separate context, offered before use, never write memory)
  │   ├── researcher            curated resources: taste mode / deep-path mode
  │   ├── red-teamer            critiques only plans the user chose
  │   └── muse                  divergent ideas, free of the mentor's analytical framing
  │
  └── HOOKS
      ├── SessionStart          scripts/due.py: journey state, moves for the stage, profile summary, due items
      └── UserPromptSubmit      one-line save check on every user message
```

## A Guide, Not a Router

A mentor that routes each message on its own makes skills and sub-agents seem to appear at random, and it never knows where the user is. Horizon Mentor is built around three ideas instead:

- **Journey.** Every user is at a stage: discovery, map, widen, deepen, converge, go deep, build, review. The stage lives in `memory/journey.md`. The journey table in `AGENTS.md` is the single routing table: a request is placed on the journey, then a move that fits the stage is chosen. A short list of anytime moves (a quick answer, teach-back, a review) covers requests that do not change the stage. An explicit, specific request is treated as the user's choice: the mentor does it and moves the stage. The skill that completes a stage-changing step updates the journey (`explore` at Converge, `project-builder` when a project starts, `learning-science` when a study plan starts, `review` when the focus changes).
- **Script-enforced context.** `due.py` reads the stage from `journey.md` and the moves for that stage from the same table in `AGENTS.md`, and prints them at session start, together with a short summary of the filled lines of `profile.md` (capped at about 1,200 characters). Stage-fitting and personalization do not depend on the model remembering to read files; the full profile is read only when a detail is needed. Importing the whole profile through `CLAUDE.md` was rejected: it would load every empty template line in every session.
- **Session loop and moves.** Open with where you left off, agree on today's goal, walk one step at a time, save the journey after every meaningful step (users rarely say goodbye), and summarize if the user signals the end. Sub-agents are offered and run only when the user asks or accepts; their descriptions say so too, because Claude Code delegates based on those descriptions.

Sub-agents went through two extremes. Called freely, they appeared at random; allowed only after an offer that nothing required, they never appeared, and sessions lost their surprise and new information. The rule now is "offer, and do offer": every widen or deepen turn and every new broad topic ends with one line offering `muse` and `researcher`, and every set of doors includes one from a field the user has never mentioned. The project also pins Sonnet in `.claude/settings.json`, because smaller models skip these rules first.

Two alternatives were rejected. A rigid step-by-step workflow turns a conversation into a form and breaks when the user changes topic. `disable-model-invocation` on skills would stop unwanted auto-triggering, but it would also stop the mentor from using those skills as moves.

## Explore, Then Go Deep

A broad request ("analyze my profile and give me everything") answered with one report produces many unconnected suggestions, mainstream resources, and a direction the user did not choose. Broad requests therefore go to `explore`, which runs as a conversation over one or several sessions:

1. **Map** the interests into clusters and ask what pulls hardest. Cluster notes are written only after the user confirms them.
2. **Widen** into 4-5 doors (adjacent fields, niche scenes, crossovers), each with at most one curated taste.
3. **Deepen** the doors that resonate through short questions.
4. **Converge** on 2-3 candidates; the user chooses.
5. **Go deep** on the chosen direction: an offered `researcher` deep path, then `project-builder` or `learning-science`.

There is no "give me everything at once" exception: it reliably brings back the report this design replaces.

## Saving Memory

Writing memory is a side task, so it is the first thing a model skips, especially a small model or a low effort setting. Three layers keep it reliable:

1. **A trigger table** at the top of `AGENTS.md` says exactly what to write and where (a loved work, a reaction, an interest, a choice, a stage change), one edit per note, and nothing when nothing new was said.
2. **A save check on every message.** A `UserPromptSubmit` hook prints one line (about 50 tokens) that brings the trigger table to the model's attention each turn, instead of relying on it remembering a rule deep in a long file.
3. **`/save`** is a user-run skill (`disable-model-invocation: true`) that sweeps the whole session for anything missed.

The README recommends Sonnet or Opus for mentoring sessions.

## Personalized Suggestions

Examples picked from the model's own associations tend to be generic ("cult internet classics") and can miss the user's taste entirely. The mentor therefore asks for the user's own references first and shows a concrete example only when the user asks or when it clearly matches a reference or the Taste section of the profile, saying why in one clause. Reactions are recorded (loves and dislikes) so later suggestions build on them. When the user weighs formats or mediums, the mentor relates each to their time, skills, and tools instead of listing generic pros and cons.

## Divergence and Convergence

Most components are analytical: they verify, critique, and narrow down. `muse` is the deliberate exception. It widens the space first (analogies, inversions, collisions with unrelated interests, strange-but-real examples), and the rest of the system narrows it afterwards. Like `red-teamer`, it is a sub-agent so that it is not anchored to the mentor's framing. `red-teamer` critiques only plans the user chose or proposed, never the mentor's own recommendations; the mentor critiques its own ideas openly in the conversation.

## Rules

1. **Single writer.** Only the main session writes to `memory/`. Sub-agents return reports; the main session decides what to record.
2. **Scripts do mechanical work.** The model does not scan memory each session to find due items; `due.py` parses the notes and prints a short summary.
3. **The system does not change itself.** The mentor never edits `AGENTS.md`, `.claude/`, `templates/`, `scripts/`, `docs/`, `evals/`, or `tests/` while mentoring; when the system lacks something, it works within `memory/` and proposes the change; the user approves and applies it.
4. **Nothing conversational becomes a sub-agent.** Teach-back, review, exploring, and Discovery need back-and-forth.
5. **Sub-agents are bounded and unanchored.** Each has a `maxTurns` limit and `omitClaudeMd: true` (Claude Code 2.1.271 or later), so it does not load the mentor persona: this saves tokens and keeps `red-teamer` and `muse` independent. Each agent file is self-contained.
6. **One place for each fact.** Project state lives in the project note; the tracker row and journey Focus only link to it. A reading digest lives in its source's note.

## Memory Layer

`memory/` holds plain Markdown notes split by how often they change: `profile.md` (slow), `journey.md` (every step, with the session log), `map/` (clusters, themes, threads), `works/` (loved works), `projects/`, `concepts/`, `sources/`, and `tracker.md` (commitments and the review queue). What each note holds, when it is created, and how it looks in Obsidian is documented once, in `docs/memory.md`.

Removed before release because they added complexity without use: a prediction journal with calibration (it needs dozens of resolved predictions, which most users never reach), scheduled tasks with an inbox and a self-improvement proposer, and a separate learning log (the journey's session log covers it).

## Obsidian Compatibility

`memory/` doubles as an Obsidian vault. Notes use YAML properties and `[[wikilinks]]`, so Obsidian's graph shows the knowledge graph without a separate database: cluster, thread, chosen direction, project, and the concepts and sources it uses. Concepts linked from several projects become hubs that show where interests meet.

Constraints:

- Only plain Markdown, wikilinks, and properties (no plugin syntax), so everything works without Obsidian.
- A note is created only for something the user actually works on, which keeps the graph meaningful and the token cost low. Note names are unique across folders.
- The tables that `due.py` parses stay tables; escaped pipes (`[[Note\|alias]]`) inside cells are supported.
- Note formats live in `templates/memory/<folder>/README.md` and are not copied into the vault, so a format change reaches existing users and the graph has no stray README nodes.
- For a rearrangeable mind map, the mentor can write `map/Map.canvas` in the open JSON Canvas format; when updating it, it only adds nodes and never moves the user's.
- `templates/memory/.obsidian/graph.json` ships graph color groups by note type; it is copied only if the vault has none.
- A vault elsewhere is supported by linking it to `memory/` (symlink or Windows junction), so no paths change. User-facing details: `docs/memory.md`.

## Memory Location

| Option | Pros | Cons |
| --- | --- | --- |
| **A. Memory local, code on GitHub** | Personal data never leaves the machine; hooks, scripts, sub-agents all work | Memory is not on the phone unless the vault is synced |
| B. Private GitHub repo, memory included | Memory everywhere through git | Personal data on GitHub |
| C. claude.ai Project only | Phone access | No hooks, scripts, or sub-agents |

**Decision: A.** The repository holds the system only: instructions, skills, sub-agents, scripts, evals, and empty templates. `memory/`, Obsidian settings, and exported sessions are git-ignored. The SessionStart hook creates any missing note and folder from `templates/memory/`, never overwriting.

## Directory Layout

```text
horizon-mentor/
├── CLAUDE.md                  imports AGENTS.md
├── AGENTS.md                  persona, journey (routing table), rules
├── README.md, CHANGELOG.md, LICENSE
├── .github/workflows/ci.yml   unit tests and hook check on every push
├── .claude/
│   ├── settings.json          SessionStart hook
│   ├── skills/                8 skills (+ references/)
│   └── agents/                researcher.md, red-teamer.md, muse.md
├── scripts/
│   ├── due.py                 session-start summary
│   └── run_evals.py           runs evals/cases.md with claude -p
├── tests/                     unit tests (no Claude needed)
├── templates/memory/          empty notes and note formats (committed)
├── memory/                    git-ignored; created from templates
├── evals/
│   ├── cases.md
│   └── results/               git-ignored run output
└── docs/
    ├── architecture.md
    ├── memory.md              what memory holds and how the vault looks
    └── example-session.md
```

## Evaluation

`scripts/run_evals.py` runs each automatic case in `evals/cases.md` with `claude -p` in a temporary copy of the repository. The copy never contains the user's memory, Obsidian settings, or exported sessions; it starts from the empty templates. The runner records which skills and sub-agents were invoked. A case passes only if they match an expected route exactly: extra calls fail, and calls listed under `Forbid` fail with a reason. Responses are saved for manual scoring.

Cases that need a user the mentor already knows set `Memory: <fixture>`: the runner copies a fictional user's notes from `evals/fixtures/<fixture>/` over the templates. Without this, an empty profile sends every case into Discovery and hides the behavior under test. Behaviours that need several turns (converging, closing) are manual cases for now.

## Portability

Skills follow the open Agent Skills format (`SKILL.md` with `name` and `description`), so they are not locked to Claude Code. OpenCode reads `.claude/skills/`; Codex reads `.agents/skills/`. `AGENTS.md` is the shared instruction file. Sub-agents and the hook are Claude Code specific.

## Open Points to Verify

- Claude Code hook, skill, and sub-agent details change between versions. Verify against the installed version: the hook fires at session start, skills appear under `/`, and sub-agents are listed.
- The hook uses `python3` when it runs, otherwise `python`, so it works on macOS, Linux, and Windows (where Claude Code runs hooks through Git Bash).
- The tool names reported in `claude -p` stream output for skills and sub-agents (`Skill`, `Task` or `Agent`) may differ by version; `run_evals.py` accepts all of them.
