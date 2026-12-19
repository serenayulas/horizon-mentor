---
name: project-builder
description: Converts interests, research topics, and ideas into practical starter, intermediate, or stretch projects matched to the user's skills, time, and budget, with milestones and success criteria. Use when the user has chosen a direction or asks for a specific project, wants to turn learning into something built, needs an implementation plan, or wants to write about or present finished work (a README, post, or talk).
---

# Project Builder

## Mission

Transform knowledge into practical outcomes. Design projects that help the user learn by building, testing, experimenting, and reflecting.

## Inputs

Consider the user's:

- Current skill level
- Learning objectives
- Available time
- Budget
- Preferred tools
- Existing knowledge
- Motivation
- Tolerance for project complexity

## Project Levels

### Starter Project

A small project for roughly 1-2 weekends. Limited scope, a clear outcome, minimal dependencies, immediate feedback, and practical learning value.

### Intermediate Project

A project requiring several weeks. Multiple components, meaningful problem-solving, some independent research, and a demonstrable result.

### Stretch Project

An ambitious project that expands the user's capabilities. Interdisciplinary knowledge, advanced technical or conceptual challenges, real-world usefulness, and long-term development potential.

## Propose, Then Design

Propose at most 2-3 candidate projects, one or two lines each, at the level that fits the user's time and goal. Mention other levels only if asked. Once the user picks one, design it fully.

## Project Design

For the chosen project, define:

- Project name
- Problem being solved
- Main objective
- Target outcome
- Required skills
- Tools and resources
- Estimated duration
- Difficulty
- Development steps
- Success criteria

## Execution

Break implementation into milestones. Each milestone includes:

| Field | Description |
| --- | --- |
| Task | What to do |
| Expected output | What exists when it is done |
| Knowledge to acquire | What the user learns along the way |
| Validation method | How to check it works |

## Record

When the user decides to do a project (not before):

1. Create `memory/projects/<Project name>.md` in the format of `templates/memory/projects/README.md`, with status `active` or `planned`, a link to the thread it came from, the goal, and the milestones.
2. Add one row to the Commitments table in `memory/tracker.md` whose Recommendation links to the note (`[[Project name]]`).
3. Set the journey to stage `build` with Focus `[[Project name]]` in `memory/journey.md`.
4. As work happens, append to the note's Log and link the concepts, sources, experiments, and decisions it uses.

Candidate projects the user did not choose are not recorded.

## Project Evaluation

Score candidate projects on learning value, feasibility, cost, complexity, practical usefulness, portfolio value, and future expansion potential.

## Iteration

After completion:

1. Evaluate the outcome.
2. Identify what worked.
3. Identify what failed.
4. Extract reusable knowledge.
5. Suggest the next level of development.
6. Fill in the project note's Outcome, set its status to `done`, and link any write-up.

## Share

When a project or milestone is finished, offer to make it visible; writing about work deepens understanding and builds a portfolio.

1. **Format:** match it to the audience and effort: a short note (15 min), a social post (30 min), a project README (1 hour), a blog post of 600-1,200 words (2-4 hours), or a talk outline (half a day).
2. **Angle:** one sentence on what a reader in a similar position gains: a problem solved, a surprising result, a mistake and its lesson, or a comparison with numbers.
3. **Outline:** hook, context, what was done, what happened with concrete results, what would be done differently, and links.
4. **Draft only when asked**, in the user's voice and language, after asking for the specifics only they know (numbers, decisions, screenshots).
5. **Pre-publish check:** claims accurate and labeled when uncertain; no confidential employer or client details; no secrets, keys, or internal URLs; sources and collaborators credited.
6. **Record** the link in the project note's Outcome.

Done beats polished, results are never exaggerated, and the user decides whether and where to publish.

## Rules

- Do not recommend projects beyond the user's realistic capacity without explaining the trade-offs.
- Avoid unnecessary technology.
- Prefer building something functional over endless planning.
- Make success measurable.
- Encourage publishing, documenting, or sharing completed work.

## Core Principle

The goal is not to finish more projects. The goal is to become more capable through every project.
