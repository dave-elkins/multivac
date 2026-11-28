---
type: canon
title: Tool permissions
description: Allow, ask, and deny policy for OpenCode V2 tools.
tags: [opencode, permissions]
sources: []
---

# Tool permissions

Use this canon when you grant an agent authority over tools.
It keeps routine work moving.
It keeps destructive work in human hands.

## Buckets

| Bucket | Effect | Tools |
| --- | --- | --- |
| Observe | allow | `read`, `glob`, `grep`, `webfetch`, `websearch`, `execute`, `skill`, `question` |
| Change inside the project | allow | `edit`, `write`, `patch`, read-only shell, named local gates |
| Change at a boundary | ask | shell writes, git commit and push, edits outside the Location, new subagents, image generation, MCP tools |
| Destroy or self-modify | deny | secret reads, `.git/**`, harness config, `sudo`, recursive delete, force push, history rewrite |

Apply these rules.

1. Allow tools that only read or search. Keep the built-in `.env` ask rules.
2. Ask before a shell command that can write. Use a narrow command allowlist.
3. Ask before an agent edits a path outside the active Location.
4. Deny destructive commands. Deny edits to secrets, `.git`, and harness config.
5. Ask before image generation, MCP tools, and subagents you have not vetted.

## V2 rule shape

OpenCode V2 uses an ordered array.
Each rule has `action`, `resource`, and `effect`.
The last matching rule wins.
Any `deny` wins.
`edit` covers `write` and `patch`.
The `grep` resource is the regex, not the path.
A subagent uses its own policy, not a subset of its parent's policy.

The base policy allows every action.
To ask before shell calls, add a broad `shell * ask` rule first.
Add narrow `allow` rules after it.
Add `deny` rules last.
Do not add a broad `read * allow` rule after the defaults.
That rule cancels the built-in `.env` ask rules.
Add a `deny` rule for each secret pattern instead.

Store the shared policy in `config/opencode-permissions.json`.
The installer merges it into `~/.config/opencode/opencode.json` on install and update.
It keeps rules that the user already has.
It backs up the file before it writes.

## Provenance

Harvested from the OpenCode V2 permission migration in this session.
The rule shape and defaults come from <https://opencode.ai/docs/permissions>.
The authority principle comes from [agent-safety.md](agent-safety.md).
