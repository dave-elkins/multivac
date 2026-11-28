# JTBD Rules and Examples

Depth for the SKILL.md. Credit: Anthony Ulwick (Outcome-Driven Innovation)
and Clayton Christensen developed the JTBD framework.

## Core principles

- Customers hire a product to make progress in a circumstance. The job is
  constant; solutions change. The job "listen to music on the go" survived
  vinyl, the Walkman, and the iPhone.
- Success is measured against desired outcomes, not features.
- A job is always situated. "Quick meal on the go" differs from
  "celebrating an occasion".

## Job statement frame

When I [situation], I want to [motivation], so I can [expected outcome].

## Good and bad job statements

| Bad | Good | Why |
| --- | --- | --- |
| "The user wants to buy a low-calorie protein bar because they are a 30-year-old athlete." | "When I am rushing between meetings and have not eaten, I want something quick and filling so I can stay focused without a sugar crash." | The bad one names features and demographics. The good one names the struggle and the progress. |
| "The user needs a dashboard with Kanban boards to track tasks." | "When my team is spread across time zones, I want a single source of truth for project status so I can stop micromanaging." | The bad one assumes the solution before the need. |
| "The customer wants a 1080p camera with night vision at the door." | "When I am away from home, I want to monitor my porch so I can feel certain my packages are safe." | The bad one describes the how, not the why. |

## Pitfalls

- A demographic opening a statement marks persona work, not JTBD. Jobs are
  universal. Anyone can be in the situation.
- A technology in the statement narrows the job.
- A missing "so I can" clause leaves no definition of success.

Test for the job: what would the user have to fire to hire this product?
Fire a cup of coffee, hire a protein bar: the job is energy.

## Main vs supporting jobs

- Main job: the reason the product is hired. Remove it and the product has
  no reason to exist.
- Supporting job: a mini-goal the user must clear to reach the main job.
  Remove it and the product still has value, with more friction.
- Supporting jobs sit at setup, maintenance, or clean-up of the main job.

Bad supporting jobs describe clicks, features, or specs ("click a blue
button to upload a CSV"). Good ones describe intent ("import my bank data
easily so I avoid manual entry").

## Hierarchy

- Main job: one primary document.
- Supporting job with more than 3 steps: its own child document under
  `supporting_jobs/`.
- Universal job map: Define, Locate, Prepare, Confirm, Execute, Monitor,
  Modify, Conclude.

## NFR elicitation

For every job step, collect the constraints that define "done" for an AI
coding agent:

- Latency: how fast must the response be?
- Cost: what is the maximum compute or token cost?
- Accuracy: what error or hallucination rate is acceptable?
- Security and reliability: what must never happen?

Every NFR carries a metric and an automated validation. An NFR without a
test is a wish, not a requirement.

## Output suite

```
docs/product/
  MAIN_JOB.md
  TECHNICAL_NFRs.md
  supporting_jobs/SUB_JOB_01.md
```

Fill it iteratively. Draft a section, ask the user for scores and
feedback, refine, then write the file.
