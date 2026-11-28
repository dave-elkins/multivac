---
type: log
title: Knowledge log
description: Append-only timeline of knowledge operations in multivac.
tags: [log, okf]
---

# Knowledge log

Append-only. Add a new entry at the end. Never rewrite an entry.
Use this entry shape:

```markdown
## [YYYY-MM-DD] <operation> | <subject>
```

Use these operations: `harvest`, `query`, `lint`, `decision`, `migrate`.
`mistake-log.md` is canon about project mistakes. It is not this log.

## [2026-11-28] migrate | OKF profile for `knowledge/`

Added `type` frontmatter to all ten canon files.
Created this log and the catalog in `index.md`.
Kept `README.md` as the GitHub landing page.
Recorded the source article as an immutable excerpt in `sources/`.
Historical canon keeps `sources: []`. No provenance was invented.
The pattern comes from
[Karpathy's gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
and [explainx.ai's guide](https://explainx.ai/blog/karpathy-llm-wiki-pattern-agent-memory-guide-2026).

## [2026-11-28] lint | Phase 2 checks and index generator

Added `knowledge_lint.py` and wired `mvac knowledge lint` and
`mvac knowledge index --write`.
The lint checks frontmatter, links, index rows, source paths, orphan canon,
log entries, and index drift.
Doctor reports findings but does not fail on them.
