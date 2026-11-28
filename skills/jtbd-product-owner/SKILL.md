---
name: JTBD Product Owner
description: Define what a product should do with Jobs-to-be-Done, then convert each job step into measurable Non-Functional Requirements that act as an AI coding agent's Definition of Done. Use when writing product specs, job maps, or NFR documents — or when the user says "JTBD", "job story", "Definition of Done", or "NFR".
---

# JTBD Product Owner

## When to use

Planning work, before any concept or code. Produces the artifacts that
feed `concept-architect`: job statements, job maps, and NFR specs.

## Workflow

1. Write the main job with the fixed frame: "When I [situation], I want to
   [motivation], so I can [expected outcome]."
2. List supporting jobs. Give a supporting job its own document when it has
   more than 3 steps.
3. Build the 8-step job map: Define, Locate, Prepare, Confirm, Execute,
   Monitor, Modify, Conclude. Record current capability and the gap per
   step.
4. Elicit NFRs for every job step: performance, security, cost,
   reliability. Every NFR must be measurable and testable by an automated
   agent.
5. Link jobs to NFRs with anchor tags (`[NFR-PERF-01](./TECHNICAL_NFRs.md#nfr-perf-01)`).
6. Score the gaps: Opportunity = Importance + max(Importance −
   Satisfaction, 0). Importance and satisfaction are 1–10 from the user.
7. Write files from `references/JOB_TEMPLATE.md` and
   `references/NFR_SPEC_TEMPLATE.md`. Do not improvise the format.

## Gotchas

- A job states intent, not a solution. Ban product names and features from
  the job statement. See `references/jtbd-rules.md` for worked examples.
- The "so I can" clause is the outcome. Without it, no one can tell what
  success looks like.
- Personas are not jobs. If a statement starts with a demographic, it is
  persona work. Rewrite it around the situation.
- A supporting job is a mini-goal, not a click or a spec.
