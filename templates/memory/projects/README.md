# Projects

One note per project the user decided to do. The tracker row for a project links here; the details live in this note. `scripts/due.py` lists projects that are `active`.

File: `projects/<Project name>.md`. Status: `planned`, `active`, `paused`, `done`, `dropped`.

```markdown
---
type: project
status: active
thread: "[[Thread it came from]]"
started: YYYY-MM-DD
---

# Project name

## Goal
What exists when it is done, and the success criteria.

## Milestones
- [ ] Task, expected output, how to validate it

## Log
- YYYY-MM-DD: what happened, what was learned

## Uses
[[A concept]], [[a source]], [[an experiment or decision]]

## Outcome
Filled in when done: what worked, what failed, what is next. Link the write-up if it was shared.
```
