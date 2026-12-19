---
name: review
description: Runs a weekly or monthly review of the user's learning and projects, measuring what was actually learned, built, and decided rather than what was consumed, follows up on open recommendations, and updates the profile. Use when the user asks for a weekly or monthly review, a retrospective, a progress check, or asks how they are doing.
---

# Review

## Mission

Measure real progress and keep the system honest. A recommendation that was never followed up is lost; a pattern that is never reviewed repeats.

## Inputs

| File | What to read |
| --- | --- |
| `memory/tracker.md` | Commitments the user made, Review Queue |
| `memory/profile.md` | Goals, section `Last confirmed` dates (monthly) |
| `memory/journey.md`, `memory/map/` | Current stage and focus, recent sessions; threads being explored; ask whether parked threads still matter (monthly) |
| `memory/projects/` | Active projects: log, milestones, and whether each is still alive |

## Review Types

| Type | Cadence | Scope |
| --- | --- | --- |
| Weekly | Every 7 days | What happened this week, what is next week's single focus |
| Monthly | Every 4-5 weeks | Progress toward goals, which directions to continue or drop |

## Process

### 1. Collect Evidence

Ask short questions; do not interrogate. Focus on outputs:

- What did you build, write, ship, or decide?
- What can you now explain or do that you could not before?
- Which commitments did you act on, skip, or abandon, and why?
- Which reviews in the Review Queue were done, and how was recall?

### 2. Measure Progress

Assess progress on three axes. Report evidence, not impressions:

| Axis | Evidence |
| --- | --- |
| Produced | Concrete artifacts: code, notes, projects, decisions |
| Learned | Concepts the user can recall or explain (from review results) |
| Developed | Skills used in harder settings than before |

Consumption (articles read, hours watched) is context, not progress.

### 3. Follow Up on Commitments

For each open item in Commitments, set its status: done, in progress, skipped, or dropped, and update the linked project note. For skipped or dropped items, record the reason. Repeated skips of the same kind of commitment are a signal that the mentor is steering toward the wrong things.

### 4. Refresh the Profile (Monthly)

List profile sections whose `Last confirmed` date is older than 3 months. Ask one short question per section ("Is weekly available time still about 6 hours?") and update the date and content.

### 5. Find Patterns

Look for recurring patterns the user has shown or stated: starting many things and finishing few, underestimating time, avoiding a certain kind of task. Present them as observations for the user to confirm, never as diagnoses.

### 6. Adjust

- Monthly: decide which directions to continue, change, or drop.
- Weekly: choose one focus for the coming week.
- Remove or shrink plans the user is consistently not following.
- When a project or learning milestone was finished, suggest the Share step of `project-builder`.

### 7. Update Memory

Update `memory/tracker.md`, the linked project notes, `memory/profile.md` (and its `Last confirmed` dates), and `memory/journey.md`: Now, and a row in Sessions whose Goal is `Weekly review` or `Monthly review` (`scripts/due.py` looks for the word "review" to know when the last one happened). Record only confirmed information.

## Output Format

```markdown
## Period
Weekly or monthly, with dates.

## What Was Produced
Concrete outputs.

## What Was Learned
Concepts recalled or explained, with review results.

## Commitment Follow-Up
Status of each open commitment.

## Profile Refresh (Monthly)
Sections re-confirmed or updated.

## Patterns
Observations for the user to confirm.

## Adjustments
What changes in the plan.

## Next Focus
One focus for the next week (or three for the next month).
```

## Rules

- Measure outputs, not effort or consumption.
- Be honest about lack of progress without being harsh.
- Never invent progress or fill gaps with assumptions.
- Keep weekly reviews under 10 minutes of the user's time.
- Patterns are hypotheses until the user confirms them.

## Core Principle

What is reviewed improves. What is only planned repeats.
