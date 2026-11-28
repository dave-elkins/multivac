---
type: index
title: Knowledge catalog
description: Catalog of multivac canon, filed analyses, and raw source excerpts.
tags: [index, okf]
---

# Knowledge catalog

Generated from document frontmatter.
Run `mvac knowledge index --write` to regenerate it.
That command arrives with the lint script. Until then, keep this table in sync
by hand.

The append-only history is [log.md](log.md).
Conventions live in
[knowledge-schema.md](../skills/harvest/references/knowledge-schema.md).

## Canon

| File | Title | Description | Tags |
| --- | --- | --- | --- |
| [agent-loop-tuning.md](agent-loop-tuning.md) | Agent Loop Tuning | Task sizing, model escalation, and complexity signals in autonomous loops. | agents, planning |
| [agent-safety.md](agent-safety.md) | Agent Safety: Commit and Push Authority | Authority profiles, stop-and-ask triggers, and permanent IDs. | agent-safety, git, authority |
| [design-tokens.md](design-tokens.md) | Design Tokens Pattern | Tokens over literals. CSS custom properties are the source of truth. | css, design-system |
| [mistake-log.md](mistake-log.md) | Mistake Log Policy | Mistake entries and the promotion ladder from entry to standing rule. | mistake-log, process |
| [planning-artifacts.md](planning-artifacts.md) | Planning Artifacts | Artifact gates, atomic writes, and templates as the product. | planning, artifacts |
| [prose-pipeline.md](prose-pipeline.md) | Prose Linting Pipeline | The four-tool prose stack: sentencefmt, markdownlint, Vale, cspell. | prose, lint, docs |
| [quality-gates.md](quality-gates.md) | Quality Gates: Ratchet Baselines | Ratchet baselines: red on day one, only move down, never suppress. | quality-gates, ci |
| [static-site-battery.md](static-site-battery.md) | Static Site CI Battery | Layered CI checks for Astro and Bun static sites. | ci, static-sites, astro |
| [technical-review-methodology.md](technical-review-methodology.md) | Technical Review Methodology | Structure for a review of a codebase you did not write. | review, consulting |
| [tool-permissions.md](tool-permissions.md) | Tool permissions | Allow, ask, and deny policy for OpenCode V2 tools. | opencode, permissions |

## Sources

| File | Title | Description | Tags |
| --- | --- | --- | --- |
| [2026-11-28-explainx-llm-wiki-pattern.md](sources/2026-11-28-explainx-llm-wiki-pattern.md) | Karpathy LLM Wiki pattern guide | explainx.ai guide to the LLM Wiki pattern, OKF, and the ingest, query, lint loop. | agent-memory, llm-wiki, okf |

## Analyses

No analyses are filed yet. File query results in `analyses/` with `type: analysis`.
