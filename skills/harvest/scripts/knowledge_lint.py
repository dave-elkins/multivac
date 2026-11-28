#!/usr/bin/env python3
"""Lint the multivac knowledge layer. Standard library only."""

from __future__ import annotations

import datetime
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
KNOWLEDGE = ROOT / "knowledge"
INDEX = KNOWLEDGE / "index.md"
LOG = KNOWLEDGE / "log.md"
SCHEMA = ROOT / "skills" / "harvest" / "references" / "knowledge-schema.md"

TYPES = {"canon", "source", "analysis", "index", "log"}
CATALOG_TYPES = {"canon", "source", "analysis"}
LINK = re.compile(r"\]\(([^)]+)\)")
ENTRY = re.compile(r"^## \[\d{4}-\d{2}-\d{2}\] (harvest|query|lint|decision|migrate) \| .+$")

HEADER = """---
type: index
title: Knowledge catalog
description: Catalog of multivac canon, filed analyses, and raw source excerpts.
tags: [index, okf]
---
"""

def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_value(raw: str):
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        return [unquote(part.strip()) for part in inner.split(",")]
    return unquote(raw)


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("unterminated YAML frontmatter")
    fields: dict[str, object] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"bad frontmatter line: {line}")
        key, raw = line.split(":", 1)
        key = key.strip()
        if key in fields:
            raise ValueError(f"duplicate frontmatter key: {key}")
        fields[key] = parse_value(raw.strip())
    return fields, text[end + 5:]


def load_docs():
    docs = []
    for path in sorted(KNOWLEDGE.rglob("*.md")):
        if path.name == "README.md":
            continue
        text = path.read_text(encoding="utf-8")
        try:
            fields, body = parse_frontmatter(text)
            errors = []
        except ValueError as exc:
            fields, body, errors = {}, text, [str(exc)]
        docs.append({"path": path, "fm": fields, "body": body, "errors": errors})
    return docs


def as_text(value: object) -> str:
    return str(value).strip('"')


def is_date(value: object) -> bool:
    try:
        datetime.date.fromisoformat(str(value))
        return True
    except ValueError:
        return False


def check_all(docs):
    errors = []
    by_path = {d["path"].resolve(): d for d in docs}

    titles: dict[str, str] = {}
    for doc in docs:
        rel = doc["path"].relative_to(ROOT)
        fm = doc["fm"]
        for message in doc["errors"]:
            errors.append(f"{rel}: {message}")

        kind = fm.get("type")
        if kind not in TYPES:
            errors.append(f"{rel}: type must be one of {', '.join(sorted(TYPES))}")
        for field in ("title", "description", "tags"):
            if not fm.get(field):
                errors.append(f"{rel}: missing {field}")
        if not isinstance(fm.get("tags"), list):
            errors.append(f"{rel}: tags must be a list")
        if "timestamp" in fm and not is_date(fm["timestamp"]):
            errors.append(f"{rel}: timestamp must be YYYY-MM-DD")
        if kind == "source" and not str(fm.get("resource", "")).startswith("https://"):
            errors.append(f"{rel}: source needs a canonical https resource")

        title = as_text(fm.get("title", ""))
        if title:
            if title in titles:
                errors.append(f"{rel}: duplicate title with {titles[title]}")
            else:
                titles[title] = str(rel)

        sources = fm.get("sources", [])
        if not isinstance(sources, list):
            errors.append(f"{rel}: sources must be a list")
        else:
            for source in sources:
                if not str(source).startswith("sources/"):
                    errors.append(f"{rel}: source path must start with sources/: {source}")
                    continue
                target = (KNOWLEDGE / str(source)).resolve()
                other = by_path.get(target)
                if other is None:
                    errors.append(f"{rel}: missing source document: {source}")
                elif other["fm"].get("type") != "source":
                    errors.append(f"{rel}: not a source document: {source}")

    texts = [(d["path"], d["body"]) for d in docs]
    texts.append((SCHEMA, SCHEMA.read_text(encoding="utf-8")))
    for path, body in texts:
        for link in LINK.findall(body):
            if link.startswith(("http://", "https://", "mailto:", "#")) or not link:
                continue
            target = (path.parent / link.split("#")[0]).resolve()
            if not target.exists():
                errors.append(f"{path.relative_to(ROOT)}: broken link: {link}")

    rows = {}
    for line in INDEX.read_text(encoding="utf-8").splitlines():
        for link in LINK.findall(line):
            rows.setdefault((INDEX.parent / link).resolve(), line)
    for doc in docs:
        if doc["fm"].get("type") not in CATALOG_TYPES:
            continue
        rel = doc["path"].relative_to(ROOT)
        row = rows.get(doc["path"].resolve())
        if row is None:
            errors.append(f"{rel}: missing from index.md")
            continue
        for field in ("title", "description"):
            value = as_text(doc["fm"].get(field, ""))
            if value and value not in row:
                errors.append(f"{rel}: index.md row has the wrong {field}")
        tags = doc["fm"].get("tags", [])
        if isinstance(tags, list):
            for tag in tags:
                if str(tag) not in row:
                    errors.append(f"{rel}: index.md row is missing tag {tag}")

    inbound: dict[pathlib.Path, int] = {}
    for doc in docs:
        if doc["fm"].get("type") not in {"canon", "analysis", "source"}:
            continue
        for link in LINK.findall(doc["body"]):
            target = (doc["path"].parent / link.split("#")[0]).resolve()
            other = by_path.get(target)
            if other is not None and other["fm"].get("type") in {"canon", "analysis"}:
                inbound[target] = inbound.get(target, 0) + 1
    for doc in docs:
        if doc["fm"].get("type") == "canon" and not inbound.get(doc["path"].resolve()):
            errors.append(f"{doc['path'].relative_to(ROOT)}: orphan canon (no inbound link)")

    entries = []
    in_fence = False
    for line in LOG.read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and line.startswith("## ["):
            entries.append(line)
    if not entries:
        errors.append("log.md: no entries")
    for entry in entries:
        if not ENTRY.fullmatch(entry):
            errors.append(f"log.md: bad entry: {entry}")
    dates = [entry[3:13] for entry in entries]
    if dates != sorted(dates):
        errors.append("log.md: entries are not in date order")

    expected = render_index(docs)
    if INDEX.read_text(encoding="utf-8") != expected:
        errors.append("index.md is out of date. Run `mvac knowledge index --write`.")
    return errors


def render_index(docs):
    lines = HEADER.splitlines() + [
        "",
        "# Knowledge catalog",
        "",
        "Generated from document frontmatter.",
        "Run `mvac knowledge index --write` to regenerate it.",
        "",
        "The append-only history is [log.md](log.md).",
        "Conventions live in",
        "[knowledge-schema.md](../skills/harvest/references/knowledge-schema.md).",
        "",
    ]

    def table(items, heading=None):
        if heading:
            lines.extend([f"## {heading}", ""])
        lines.extend([
            "| File | Title | Description | Tags |",
            "| --- | --- | --- | --- |",
        ])
        for doc in items:
            rel = doc["path"].relative_to(KNOWLEDGE)
            values = [
                as_text(doc["fm"].get("title", "")),
                as_text(doc["fm"].get("description", "")),
                ", ".join(str(tag) for tag in doc["fm"].get("tags", [])),
            ]
            cells = [value.replace("|", "\\|") for value in values]
            lines.append(f"| [{rel.name}]({rel}) | " + " | ".join(cells) + " |")
        lines.append("")

    def ordered(kind):
        return sorted(
            (d for d in docs if d["fm"].get("type") == kind),
            key=lambda d: d["path"].name,
        )

    table(ordered("canon"), "Canon")
    table(ordered("source"), "Sources")
    lines.extend(["## Analyses", ""])
    analyses = ordered("analysis")
    if analyses:
        table(analyses)
    else:
        lines.append("No analyses are filed yet. File query results in `analyses/`.")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv):
    if not argv or argv[0] not in {"lint", "index"}:
        print("usage: knowledge_lint.py {lint|index [--write]}")
        return 2
    mode = argv[0]
    write = False
    for arg in argv[1:]:
        if mode == "index" and arg == "--write":
            write = True
        else:
            print(f"unknown argument: {arg}")
            return 2

    docs = load_docs()
    if mode == "index" and write:
        INDEX.write_text(render_index(docs), encoding="utf-8")
        print("index: regenerated")
        docs = load_docs()

    errors = check_all(docs)
    label = "knowledge lint" if mode == "lint" else "knowledge index"
    if errors:
        print(f"{label}: FAIL")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"{label}: ok ({len(docs)} documents)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
