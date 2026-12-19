---
name: save
description: Sweeps the current session and writes everything new and lasting that the user said into memory, catching what was missed during the conversation. Run only when the user types /save.
disable-model-invocation: true
---

# Save

## Mission

Make sure nothing the user said in this session is lost. This is a safety net for the Saving rules in `AGENTS.md`, run by the user.

## Process

1. **Read the current notes** you will touch: `memory/journey.md`, `memory/profile.md`, and the relevant notes in `memory/map/`, `memory/works/`, and `memory/projects/`.
2. **Go through the session from the start.** List everything new and lasting the user said: works they love or dislike, reactions to suggestions, interests, facts and constraints, confirmed clusters and themes, threads and reactions to doors, choices, commitments, and the current stage and next step.
3. **Compare with the notes.** Keep only what is missing or out of date.
4. **Write** each item to its note as the Saving table in `AGENTS.md` says, one edit per note, in the user's words. Use the formats in `templates/memory/<folder>/README.md`. Update journey Now and add a row to Sessions.
5. **Report** in three to five lines what you added or changed, grouped by note.

## Rules

- Record only what the user said or confirmed; never invent preferences or turn your own suggestions into the user's choices.
- Ideas the user did not choose go to `memory/map/` as unchosen, never to `memory/tracker.md`.
- Do not duplicate: extend an existing note instead of creating a second one with the same subject.
- If nothing is missing, say so in one line.

## Core Principle

What is not written down is forgotten by the next session.
