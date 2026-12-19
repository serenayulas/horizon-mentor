# Sources

One note per resource the user actually read, watched, used, or saved, not every taste shown while exploring. When the user processes what they read, the `reading-digest` skill writes the digest into this note. A source used by several threads or projects becomes a hub in the graph.

File: `sources/<Short title>.md`. Status: `to read`, `reading`, `done`, `abandoned`. Kind: `paper`, `book`, `essay`, `repo`, `talk`, `course`, `community`, or `tool`.

```markdown
---
type: source
kind: paper
url: https://...
status: done
---

# Short title

Author, year, and one line on what it is.

## Why It Mattered
The user's take in one or two lines.

## Notes
Optional, from `reading-digest`: 3-7 atomic notes, followed by `## Evidence Strength` and `## Recall Questions` sections (the questions also go to the Review Queue).

## Related
[[A concept]], [[a project]], [[a thread]]
```
