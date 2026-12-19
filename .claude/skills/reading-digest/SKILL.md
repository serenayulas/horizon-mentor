---
name: reading-digest
description: Turns something the user has read (a paper, article, book chapter, or documentation) into a few atomic notes, the user's own take, and recall questions that feed the review queue, and guides a three-pass reading for research papers. Use when the user shares or mentions something they read, wants to remember or process it, or asks how to read a paper efficiently.
---

# Reading Digest

## Mission

Close the gap between reading and knowing. A text that is read but not processed is mostly forgotten within days; a few notes in the user's own words and a handful of recall questions keep it usable.

## Process

### 1. Purpose

Ask what question the reading should answer, or why the user picked it. The purpose decides how deep to go.

### 2. Reading Depth (Research Papers)

For papers, use the three-pass method (S. Keshav, "How to Read a Paper"):

| Pass | Time | Goal |
| --- | --- | --- |
| 1 | 5-10 min | Title, abstract, introduction, headings, conclusion. Decide on the five Cs: category, context, correctness, contributions, clarity |
| 2 | About 1 hour | Figures, main argument, evidence. Note unfamiliar references |
| 3 | Several hours | Mentally re-implement the work and challenge its assumptions |

Recommend stopping after pass 1 or 2 when the paper does not serve the purpose. Most papers do not need pass 3.

### 3. Atomic Notes

Write 3-7 notes, each holding one idea, phrased in the user's words where possible. Each note includes:

- The idea in one or two sentences
- Where it comes from (section or page)
- A link to a related concept the user already knows, if there is one

### 4. The User's Take

Ask the user two or three short questions and record their answers, not your own:

- What convinced you, and what did not?
- How does this connect to your work or projects?
- What would you do differently because of it?

### 5. Recall Questions

Write 3-5 questions answerable from memory: at least one factual, one conceptual ("why does X work?"), and one applied ("how would you use X in Y?"). Add them to the Review Queue in `memory/tracker.md`.

### 6. Evidence Check

Mark the strength of the main claims, as the claim labels in `AGENTS.md` (Coaching Principles) ask: established result, preliminary finding (single study, small sample, preprint), or opinion.

## Output Format

```markdown
---
type: source
kind: paper
url: https://...
status: done
---

# Short title

Author, year, and why it was read.

## Why It Mattered
The user's own answers to the questions in step 4.

## Notes
3-7 atomic notes.

## Evidence Strength
Main claims and how strong they are.

## Recall Questions
3-5 questions, added to the Review Queue.

## Related
[[Concept]], [[Thread or project]]
```

Save the digest as the source's note, `memory/sources/<Short title>.md` (format in `templates/memory/sources/README.md`), creating it or adding to it. Link it to the concepts it covers (`memory/concepts/`) and to the thread or project it serves.

## Rules

- If the user has not read the text yet, do not summarize it for them in place of reading: suggest pass 1 and a purpose instead.
- Summarize in your own words; do not reproduce long passages of the source.
- The "Why It Mattered" section must contain the user's views, never invented ones.
- Keep it short: a digest longer than the user's attention span will not be reviewed.

## Core Principle

Reading is input. Notes in your own words and questions you can answer later are what turn it into knowledge.
