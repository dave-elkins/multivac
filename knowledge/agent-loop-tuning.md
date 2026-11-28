---
type: canon
title: Agent Loop Tuning
description: Task sizing, model escalation, and complexity signals in autonomous loops.
tags: [agents, planning]
sources: []
---

# Agent Loop Tuning

How to size tasks and escalate models in an autonomous agent loop. Apply
when an agent executes tickets without a human in the loop.

Harvested from the prdct-firsttry repo (bead complexity chat, 2026-03-19).

## Task sizing

Score a task before you assign it. Count acceptance criteria,
implementation steps, new dependencies, and architectural decisions.
Weight them: acceptance criterion x2, step x3, dependency x10,
architectural decision x15.

- Score under 20: simple. Assign to the junior model.
- Score 20 to 40: medium. Assign to the mid model.
- Score over 40: split the task.

A task with about 9 acceptance criteria, or with 2 or more new
dependencies, is too large. Split along dependency lines, not along
checklists. Each split task must be completable in one attempt.

## Model escalation

Give the junior model most of the attempts before you escalate. Junior
models self-correct on retry. Early escalation wastes cost when the fix
is simple.

Split the attempt budget 50:25:25 across junior, mid, and senior models.
Calibrate the budget to the task. Five attempts is too few for integration
work against an external API.

## Complexity signals at runtime

Split the task or escalate when any of these holds:

1. The senior model still reports issues after two attempts.
2. The same issue returns across attempts.
3. Total time on one task passes 30 minutes.
4. The reported issues are architectural, not implementation bugs.

## Metrics to watch

- Completion rate by complexity score. Track the percent completed within
  N attempts, per score range.
- Attempts per task. Target under 3 for simple tasks.
- Time per task. Over 30 minutes signals a split.
- Issues by model tier. A junior model that repeats the same issue needs
  escalation. A senior model that finds new issues signals a design
  problem, not a bug.

## Provenance

prdct-firsttry `docs/chats/bead-complexity-management.md`. The bead IDs in
that chat are repo-specific. The heuristics are the harvest.

## Related canon

- [Planning artifacts](planning-artifacts.md) — gates that a split task must pass.
- [Quality gates](quality-gates.md) — the baselines that bound retries.
