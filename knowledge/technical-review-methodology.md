---
type: canon
title: Technical Review Methodology
description: Structure for a review of a codebase you did not write.
tags: [review, consulting]
sources: []
---

# Technical Review Methodology

How to structure a review of a codebase you did not write. Apply to
consulting engagements, due diligence, and pre-acquisition audits.

Harvested from the clarafi-analysis and clarafi-technical-review-dave
repos.

## Structure

Run parallel work streams. Give each stream a named companion document.
Typical streams: static analysis, tenant or data isolation, auth and
session, financial calculations, and a STRIDE threat model.

Manually verify every finding before you count it. Automated tools emit
false positives. Exclude them first. State this in the report.

## Executive summary format

1. Scope and method. One table: report, focus, method.
2. Headline findings. The three that matter most, each with a severity.
3. The numbers behind them. One table of measured counts.
4. Root-cause patterns. Two or three systemic patterns that explain most
   findings. Fix the pattern, not each instance.
5. Remediation roadmap. Week 1 closes the critical findings. Weeks 2 to 4
   close the severe findings. Months 2 to 3 do the structural work.
6. What is genuinely good. Balance the report. Name the strengths. State
   what kind of failure the failures are.
7. Requires ops input. List what code alone cannot answer.

## Claims verification

When the product makes public marketing claims, verify them:

1. Scrape the claims into a numbered catalog. Record the source page for
   each claim.
2. Rate each claim against the code: Implemented, Partial, Stub, or Not
   found.
3. Cite file and line evidence. For each rating below Implemented, record
   the gap and a risk class.

Quantified performance claims ("97% accuracy", "2+ hours saved daily")
are the high-risk set. Verify them first.

## Findings backlog

Track every finding in a backlog file (CSV or XLSX): id, severity, file,
status. Mark findings that need client answers as "blocked on client".
Write a numbered question list for the client. Map each question to the
finding it will close or upgrade. Order the list by severity impact and
note the effort to answer.

## Root-cause patterns seen

- Convention instead of enforcement. The safe pattern exists in the
  codebase but is optional per call site. Make it mandatory middleware plus
  a CI rule.
- Silent degradation in production. Config values fall back to insecure
  defaults. Nothing fails. Make missing production config fail fast.
- Agent-generated code without guardrails. Linters, typecheck gates, and
  build verification must mechanically constrain AI-written code.

## Provenance

clarafi-analysis review documents, clarafi-technical-review-dave review
packet. The client findings are engagement-specific. The structure is the
harvest.

## Related canon

- [Quality gates](quality-gates.md) — the guardrails that reviews look for.
