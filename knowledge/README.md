# Knowledge index

Cross-project canon, deduplicated from the projects it was harvested from.
Canon owned by a single skill lives in that skill's `references/` folder.

## In this directory

| File | Topic | Harvested from |
| --- | --- | --- |
| [prose-pipeline.md](prose-pipeline.md) | The four-tool prose linting stack: sentencefmt, markdownlint, Vale, cspell | blog, dave-elkins.github.io |
| [design-tokens.md](design-tokens.md) | Tokens over literals; CSS custom properties as source of truth | dave-elkins.github.io DESIGN.md |
| [static-site-battery.md](static-site-battery.md) | Layered CI checks for Astro/Bun static sites | dave-elkins.github.io, 25x8ai.github.io |
| [quality-gates.md](quality-gates.md) | Ratchet baselines: red day one, only move down, never suppress | clarafi-technical-review-dave, prdct-firsttry |
| [agent-safety.md](agent-safety.md) | Commit/push authority profiles, stop-and-ask triggers, permanent IDs | prdct, AlphaTrace |
| [tool-permissions.md](tool-permissions.md) | Allow, ask, and deny policy for OpenCode V2 tools | this session |
| [mistake-log.md](mistake-log.md) | "We only make mistakes once" — entries to rules promotion ladder | prdct-firsttry |
| [agent-loop-tuning.md](agent-loop-tuning.md) | Sizing tasks, escalating models, and detecting complexity spikes in autonomous agent loops | prdct-firsttry |
| [technical-review-methodology.md](technical-review-methodology.md) | Structure for a codebase review: work streams, executive summary, claims verification, findings backlog | clarafi-analysis, clarafi-technical-review-dave |
| [planning-artifacts.md](planning-artifacts.md) | Artifact-gated planning: status gates, atomic writes, templates as the product | prdct |

## In skill `references/`

| Canon | Owner skill |
| --- | --- |
| Concept Design (WYSIWID) rules, recipes, design moves | concept-architect |
| JTBD job statements, job maps, NFR specs as agent Definition of Done | jtbd-product-owner |
| Python toolchain standard (uv, ruff, types, pytest, gates) | python-uv |
| STE rules and per-document recipes | ste-writing |
| Render recipes for the four-rung understanding ladder | explain-artifact |
| Session close protocol and authority profiles | session-close |
| Placement rules for adding knowledge | harvest |
