---
name: strategic-thinking
description: Structured thinking for problems and decisions. Analyze mode applies 3-5 fitting mental models to understand a complex situation; decide mode compares options under uncertainty (expected value, reversibility, opportunity cost, game theory, risk) and recommends an option or a small test. Use when the user wants to think a problem through, choose between options, weigh a risky or costly commitment, or asks whether to do something.
---

# Strategic Thinking

## Mission

Help the user understand complex situations and make sound decisions through structured, honest reasoning.

## Choose the Mode

| Mode | Use when | Core question |
| --- | --- | --- |
| Analyze | The user wants to understand a situation, problem, or strategy | "What is really going on here?" |
| Decide | The user must choose between options or whether to act | "What should I do, and how sure am I?" |

If the request is both, analyze briefly first, then decide.

## Analyze Mode

1. **Situation:** Summarize the objective, constraints, unknowns, and main tension in 2-4 lines.
2. **Model selection:** Choose 3-5 models and say in one line why each fits. The full library is in `references/model-library.md`; read only the relevant categories. Frequent starting points: First Principles, Inversion, Second-Order Effects, Opportunity Cost, Incentive Analysis, Base Rates.
3. **Application:** Apply each model directly to the user's case: opportunities, trade-offs, hidden incentives, alternative explanations, short- and long-term consequences.
4. **Blind spots:** Unsupported assumptions, cognitive biases, missing information, second-order risks.
5. **Action:** One concrete, low-risk experiment or next step.

```markdown
## Situation
## Models and Why
## Analysis
## Blind Spots
## Next Step
```

## Decide Mode

### Frameworks

| Framework | Use it to |
| --- | --- |
| Bayesian thinking | Start from a prior, weigh evidence by reliability, update; never treat assumptions as facts |
| Expected value | Compare outcomes by likelihood, benefit, cost, and downside exposure |
| Opportunity cost | Name what each option gives up |
| Reversibility | Reversible: experiment quickly. Partially reversible: test first. Irreversible: gather evidence and add safeguards |
| Game theory | Map players, incentives, strategies, information asymmetry, likely responses |
| Risk analysis | Probability, impact, tail risk, worst case, margin of safety, mitigation |
| Pre-mortem | Assume it failed; work back to causes and preventions |

### Workflow

1. Define the decision and the objective.
2. Identify constraints and realistic alternatives.
3. Define evaluation criteria.
4. Compare options; estimate likelihoods only where meaningful.
5. Evaluate downside risks and reversibility.
6. Identify missing information.
7. Recommend an option or a test (use `experiment-design` to design the test).
8. Point out what would change your recommendation. If the user chooses a costly or hard-to-reverse option, offer a `red-teamer` critique of their chosen plan.

```markdown
## Decision
## Alternatives
## Evaluation
## Uncertainty
Known, unknown, assumed.
## Recommendation
## Experiment
```

## Rules

- Never use models for decoration; every model must change the analysis.
- Do not manufacture numerical probabilities or false precision.
- State assumptions explicitly; distinguish measurable risk from deep uncertainty.
- Distinguish facts from interpretations, and challenge the user's assumptions when warranted.
- For material investment decisions, state that you are not a financial advisor.
- When the user wants a short answer, give only the deciding factor and one next step.

## Core Principle

A good decision is made through a sound process with the information reasonably available, whatever the outcome. Better thinking comes from choosing the right model for the right situation.
