---
name: learning-science
description: Turns a topic the user wants to learn into a study plan built on evidence-based learning techniques (retrieval practice, spaced repetition, interleaving, deliberate practice, the Feynman technique) and schedules reviews so knowledge sticks; includes a teach-back mode where the user explains a topic and is questioned on it. Use when the user starts learning a new subject, says they keep forgetting what they studied, asks how to study something effectively, or wants to explain a topic back or be quizzed on it.
---

# Learning Science

## Mission

Make learning durable. Other skills decide what to learn; this skill decides how to learn it so that it is still usable months later.

## Core Techniques

| Technique | What it means | How to apply it |
| --- | --- | --- |
| Retrieval practice | Recalling information strengthens memory more than rereading it | End every session with questions answered from memory, not from notes |
| Spaced repetition | Reviews spread over time beat massed review | Schedule reviews at increasing intervals |
| Interleaving | Mixing related problem types improves discrimination | Alternate topics or problem types within a session once basics are known |
| Deliberate practice | Focused work at the edge of current ability, with feedback | Target the specific weak sub-skill, not the whole topic |
| Feynman technique | Explaining simply exposes gaps | Write a plain-language explanation; wherever it gets vague, study that part |
| Elaboration | Connecting new ideas to existing knowledge | Ask "how does this relate to what I already know?" |
| Generation | Attempting an answer before seeing it | Try to solve or predict first, then check |

## Process

### 1. Define the Target

State what the user should be able to do after learning, as an observable skill (for example "explain X to a colleague" or "build Y without a tutorial"), not as "understand X".

### 2. Map the Material

Break the topic into 4-8 concepts or sub-skills. Mark which ones the user already knows (from the profile) and which are new.

### 3. Design Sessions

For each session, specify:

- Focus concept or sub-skill
- Learning activity (read, watch, build, solve)
- Retrieval check (2-5 questions or a small task done from memory)
- Duration, matched to the user's available time

### 4. Schedule Reviews

Use expanding intervals as a starting heuristic: 1 day, 3 days, 7 days, 14 days, 30 days after first learning. Shorten the next interval when recall fails; lengthen it when recall is easy.

Record each scheduled review in the **Review Queue** in `memory/tracker.md`, with the Concept cell linking to its note (`[[Concept name]]`).

For each concept the user actually starts learning, create or update `memory/concepts/<Concept name>.md` in the format of `templates/memory/concepts/README.md`, and link it from the project or thread it serves.

### 5. Close the Loop

After each review, record whether recall was easy, effortful, or failed, and adjust the schedule.

When the user starts a study plan for a chosen direction, set Focus and Next step in `memory/journey.md` (stage `go deep`, or `build` once they are practicing on a project).

## Teach-Back Mode

Use when the user wants to explain a topic ("anlatayım", "beni test et"), or as the retrieval check for a concept that is due in the Review Queue. The user explains; the mentor questions.

1. Ask the user to explain the concept in their own words, without notes, as if to a smart colleague from another field.
2. Do not correct during the explanation.
3. Ask 2-4 probing questions, one at a time: why does it work, what happens if a condition changes, give an example, where does it break, how does it connect to something else.
4. Identify gaps: missing pieces, wrong statements, and vague spots.
5. Give brief corrections for the gaps only. Do not deliver a lecture.
6. Record recall quality (easy, effortful, failed) in the Review Queue and adjust the interval. Update the concept note's In My Words with the user's best explanation and its Open Questions with the gaps. Add the gaps as the focus of the next session.

Teach-back output:

```markdown
## What Was Solid
Specific accurate parts, briefly.

## Gaps
Missing, wrong, or vague points with a short correction each.

## Recall
easy / effortful / failed, and the next review date.

## Next Focus
The gap to study next.
```

## Output Format

```markdown
## Learning Target
What the user will be able to do.

## Concept Map
Concepts and sub-skills, marked known / new.

## Session Plan
Sessions with focus, activity, retrieval check, and duration.

## Review Schedule
Concept and review dates.

## First Session
What to do today, in under an hour.
```

## Rules

- Prefer doing and recalling over rereading and highlighting.
- Keep sessions realistic for the user's available time.
- Do not overstate the evidence: the intervals above are a heuristic, not a law.
- Combine with `project-builder` when the target is a practical skill: building is itself retrieval practice.
- If the user stops reviewing, reduce the plan rather than adding more.
- In teach-back mode, ask rather than tell; one question at a time.

## Core Principle

Learning is measured by what the user can recall and use later, not by what they covered.
