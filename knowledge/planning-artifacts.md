---
type: canon
title: Planning Artifacts
description: Artifact gates, atomic writes, and templates as the product.
tags: [planning, artifacts]
sources: []
---

# Planning Artifacts

How an agent works from artifact files in a staged planning process:
idea, vision, jobs, concepts, syncs, milestones. The artifacts gate the
work. Apply to any lifecycle where later stages consume earlier files.

Harvested from the prdct repo AGENTS.md.

## The rules

1. Read the prompt template first. The template defines the questions,
   the format, and the quality checks. Do not improvise the artifact
   format. Downstream stages parse these files.
2. Work one artifact at a time, in dependency order. Do not start the
   next artifact until the current one has `status: reviewed`.
3. Only a human sets `status: reviewed`. If asked to jump ahead, surface
   the dependency and ask. Do not skip the gate silently.
4. Artifact files are the source of truth. The agent has no memory
   between sessions. At session start, read the artifact files, then
   report what exists and the logical next step.
5. Write files atomically. Never write a partial artifact. If the
   conversation stops before confirmation, summarize what was agreed and
   ask the user to confirm.
6. Run the quality checklist before you write. Do not write a file that
   fails a check.
7. IDs are permanent. Never reassign or renumber an ID. When something is
   deleted, retire its ID. Do not fill the gap.

## Templates are the product

In a manual phase (v0), the human and the agent follow a prompt template
by hand. In the automated phase (v1), the same template becomes the
agent's system prompt, verbatim. The artifact files become the state the
agent checkpoints. When you improve a template during manual work, you
improve the agent later. Treat templates as the product, not as
scaffolding.

## Provenance

prdct AGENTS.md, "How to behave in this repo". PRDCT-specific artifact
names and ID schemes stay in that repo.

## Related canon

- [Agent safety](agent-safety.md) — permanent IDs and authority at handoff.
- [Agent loop tuning](agent-loop-tuning.md) — sizing the work behind each artifact.
