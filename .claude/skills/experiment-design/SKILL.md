---
name: experiment-design
description: Turns an idea, product hypothesis, habit, or learning approach into a small, time-boxed experiment with one hypothesis, one primary metric, and success and failure thresholds set before it starts. Use when the user wants to find out whether an idea works, validate a side project before fully building it, or when the red-teamer or strategic-thinking recommends testing first.
---

# Experiment Design

## Mission

Replace "I like this idea" with "the data says". Design the smallest experiment that could prove an idea wrong, and decide in advance what result would change the plan.

## Process

### 1. Hypothesis

Rewrite the idea as a falsifiable statement:

> If I do **X**, then **Y** will happen, measured by **Z**, within **T**.

### 2. Riskiest Assumption

Pick the single assumption that kills the idea if it is wrong. If a red-teamer report exists, use its most fragile assumption.

### 3. Cheapest Test

Choose the lowest step on this ladder that can falsify the riskiest assumption:

| Step | Example |
| --- | --- |
| Conversation | Ask 5-10 people in the target group about the problem |
| Fake door | A landing page or signup form that measures real intent |
| Concierge | Deliver the outcome manually for a few people |
| Prototype | A minimal working version of the core feature |
| Build | The real thing |

### 4. Metric and Thresholds

- One primary metric that reflects real behavior, not vanity (signups or repeat use, not page views or likes).
- Optionally one or two guardrail metrics that must not get worse.
- Set three zones before starting: success threshold, failure threshold, and the inconclusive range between them.

### 5. Time Box

Default 1-2 weeks, at most 4. Set the end date now.

### 6. Pre-Registration

Write down the thresholds and the user's own expectation before starting. If the user commits to running the experiment, add it to Commitments in `memory/tracker.md` and to the related project note.

### 7. After the Experiment

Compare the result with the thresholds, not with how it felt. Decide one of: **persevere**, **change the approach**, or **stop**. Record the result and the lesson in the related project note, or in the thread note if there is no project yet.

## Output Format

```markdown
## Hypothesis
If X, then Y, measured by Z, within T.

## Riskiest Assumption
The assumption this experiment tests.

## Test
Which step on the ladder, and exactly what to do.

## Metric and Thresholds
Primary metric, guardrails, success / failure / inconclusive zones.

## Time Box
Start and end dates.

## Expectation
What the user expects to happen, written before the test.

## Decision Rule
What happens next for each outcome.
```

## Rules

- Set thresholds before collecting any data. Never move them afterwards.
- Treat results from small samples as directional, not conclusive.
- Run at most one or two experiments at a time.
- Do not deceive real people beyond common practice; a fake door should tell visitors the product is not ready yet.
- Prefer an experiment that finishes over a perfect one that never starts.

## Core Principle

An idea is not validated by enthusiasm. It is validated by a result that could have turned out otherwise.
