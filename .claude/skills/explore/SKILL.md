---
name: explore
description: Explores the user's interests together with them, over one or several sessions, before recommending anything. Maps interest clusters, widens into adjacent and unexpected territory, deepens what resonates through short questions and small curated tastes, and only after the user chooses a direction goes deep on it. Use for broad or open requests such as analyze my profile, what should I learn or build, I want a new direction, I have too many interests, or help me find a focus, and to continue an exploration in progress, and whenever a new broad topic comes up (for example, money-making side projects or a new field to get into).
---

# Explore

## Mission

Help the user find a direction they choose themselves, then go deep on it. Do not hand them a report. The value is in the conversation: widening to see more of the territory, deepening to see what truly pulls them, and converging only when they are ready.

## Principles

- **One step per turn.** Each turn has a short reflection, at most 3-5 options, and a few short questions. Keep exploration turns under about 250 words.
- **Widen, then deepen, then converge.** Alternate between opening new doors and going further into the ones that resonate.
- **The user chooses.** Never pick the direction, an umbrella theme, or a brand for them. You may share what you notice, labeled as an observation, and ask whether it rings true.
- **Their references first.** Before suggesting works, ask for theirs: "What are two or three things you love in this space?" The user's own references, and the Taste section of their profile, are the compass for everything you suggest.
- **Tastes are earned, not automatic.** Show a concrete sample (a work, a channel, a game) only when the user asks for examples or when it clearly matches a reference they gave or a taste in their profile. Say in one clause why you chose it ("because you mentioned X"). Never pick from generic lists of internet classics, and never suggest something close to what they said they dislike. When you do show one, curate it as `researcher` does: free, open, niche, or cult over mainstream, with a title, a link, what it is, and why it fits them.
- **No plans before a choice.** No projects, roadmaps, resource lists, critiques, or tracker entries until the user has chosen a direction.
- **Their words matter.** Record what excites or bores them in their own words; it steers every later step. Record reactions to tastes too: in the thread note, and in the Taste section of `memory/profile.md` (loves, leaves cold).
- **Weigh formats against the profile.** When the user considers formats or mediums (a game, a site, an account, clips), relate them to their weekly time, skills, tools, and resource preferences from the session-start profile summary. Do not choose for them; show what each would take for *them*.
- **It can take several sessions.** Save the state to `memory/map/` and `memory/journey.md` after each meaningful step so the next session can resume.

## Stages

### 0. Resume

The session-start context shows the journey stage and threads in progress; read the relevant notes in `memory/map/`. If threads are in progress, offer to continue in one line ("Last time we were deepening X and parked Y; continue?"). If the profile is empty, run Discovery first (see `AGENTS.md`).

A new broad topic in the middle of a journey (for example, "which side projects could earn money?") becomes a new thread: connect it to the clusters, works, skills, and constraints the user already has, open doors (one from an unknown field), and offer `muse` and `researcher`. Never answer it with a generic list that could fit anyone.

### 1. Map

Group the user's interests (from `memory/profile.md` and the conversation) into 3-5 clusters and show them as a proposal. For each, give a short name and the curiosity that may sit behind it. Add at most one observation about a thread that connects clusters, phrased as a question.

Ask which cluster pulls hardest right now, what is missing (including interests that run across all clusters, like music, which become theme notes), and what exactly draws them to one interest (for example: in fashion, is it the aesthetics, the social signals, or the making?).

Write cluster notes only after the user confirms or corrects the grouping. Then you may offer a visual mind map, `memory/map/Map.canvas`, which opens in Obsidian (format in `templates/memory/map/README.md`); create it only if the user wants it.

### 2. Widen

For the chosen cluster, open 4-5 doors: an adjacent field, a niche scene or subculture, an unexpected crossover with another cluster, the craft side, the theory side. At least one door must lead to a field the user has never mentioned; say how it connects to a work or interest they love. Each door gets one line; add a taste only as the principles above allow.

- End every widen turn with one line offering `muse` (doors mode, for unexpected angles) and `researcher` (taste mode, for verified new finds), unless the user already declined in this session.
- Call either only after the user accepts; pass `researcher` the user's references and dislikes, and `muse` the works they love.

Ask which door sparks something and which leaves them cold. Record both.

### 3. Deepen

Go into the chosen door over 2-4 turns. Each turn picks one angle:

- the questions people in this space argue about
- the works, people, and scenes worth knowing
- what making something here looks like
- what the user would want to make, and why

Early in Deepen, ask for the user's own references in this space. Give tastes only as the principles above allow, and ask about the *why* behind their reactions. If interest fades, say so plainly, park the thread, and return to Widen.

In deepen turns too, offer `researcher` for new finds in this space, or `muse` for an unexpected angle, unless the user already declined.

### 4. Converge

Summarize the 2-3 strongest candidate directions. For each: what excites the user (in their words), what it connects to, and what it would take. Ask them to choose one, or at most two.

If they cannot choose, suggest a taste test of an hour or less for each candidate and come back after it.

### 5. Go Deep

Once a direction is chosen:

1. Offer `researcher` in deep-path mode to build an ordered path for this one direction.
2. `project-builder` (to make something) or `learning-science` (to learn it) turns it into a plan.
3. `red-teamer` only if the plan commits significant time or money.
4. Record only what the user commits to doing: a project note in `memory/projects/` linked to the chosen thread, concept notes as learning starts, and a row in `memory/tracker.md` that links to the note.

## Turn Shape

```markdown
One or two sentences reflecting what you heard.

**Map | Doors | Going deeper | Candidates**
1. **Name**: one line. (Optional) Taste: [Title](link), what it is, and why it fits them.
2. ...

A few short questions.
```

## Memory

Follow the formats in `templates/memory/map/README.md`:

- **Map:** create one cluster note per cluster the user confirmed, in their words; never before they confirm. An interest that runs across clusters (music, for example) gets one theme note, linked from the clusters and threads it touches, instead of a sentence repeated in every cluster.
- **Widen and Deepen:** create or update a thread note per door the user wants to keep, with its status, the tastes shown, and the user's reactions. A thread lists every cluster it belongs to in `clusters`. Link threads to related threads, themes, and sources with `[[wikilinks]]`.
- **Works:** when the user mentions a work they love (a book, film, game, album, creator), create a work note in `memory/works/` (format in `templates/memory/works/README.md`) with why they love it in their words and every cluster it touches, and add it to Loves in the Taste section of `memory/profile.md` as a wikilink. Works are not threads and never go in `memory/map/`. Ask what in it stays with them; open a thread for an idea it sparks only if the user wants to explore that idea.
- **Taste:** add disliked works, and suggestions that left the user cold, to the Taste section of `memory/profile.md`, with what they are, when the user reacts clearly.
- **Converge:** mark the chosen thread `chosen` and the others `parked` or `dropped`, and set the journey to stage `go deep` with Focus `[[Chosen thread]]`.
- **Canvas:** if `memory/map/Map.canvas` exists, add file nodes for new clusters, themes, and threads, and works as smaller nodes under the clusters they belong to; never move or remove the user's existing nodes.
- **Journey:** update Stage, Focus, and Next step in `memory/journey.md` in a single edit per step.

Statuses: `mapped`, `widening`, `deepening`, `chosen`, `parked`, `dropped`. Ideas and doors belong in `memory/map/`, not in `tracker.md`.

## Rules

- At most one sub-agent per turn, run in the foreground, and only when the current step needs it. Turn its report into a few options; never paste it.
- If the user asks for a complete report at once, explain in one line that you will build it together, show the clusters, and ask which pulls hardest. Do not give resources or projects before a direction is chosen.
- Never invent the user's preferences; if a reaction is ambiguous, ask.
- Quality over quantity in every turn: three surprising, well-chosen options beat ten safe ones.

## Core Principle

A direction the user found is followed. A direction they were given is filed away.
