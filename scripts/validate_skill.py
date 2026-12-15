#!/usr/bin/env python3
"""Validate the skill package structure and local references.

Usage:
    python scripts/validate_skill.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "academic-english-toolkit"
SKILL_MD = SKILL_DIR / "SKILL.md"

REQUIRED_REFS = [
    "writing-paragraphs.md",
    "using-sources.md",
    "referencing-ieee.md",
    "reading-research.md",
    "listening-notes.md",
    "presentations.md",
    "academic-language.md",
    "study-and-exams.md",
    "checklists.md",
]

errors: list[str] = []
warnings: list[str] = []


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter.")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter is not closed.")
    block = text[4:end]
    data: dict[str, str] = {}
    for line in block.splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def main() -> int:
    if not SKILL_MD.is_file():
        errors.append(f"Missing {SKILL_MD}")
        return report()

    text = SKILL_MD.read_text(encoding="utf-8")
    try:
        meta = frontmatter(text)
    except ValueError as exc:
        errors.append(str(exc))
        meta = {}

    name = meta.get("name", "")
    description = meta.get("description", "")
    if name != "academic-english-toolkit":
        errors.append(f"Unexpected skill name: {name!r}")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name or ""):
        errors.append(f"Skill name must be lowercase letters, digits, and hyphens: {name!r}")
    if len(name) > 64:
        errors.append("Skill name exceeds 64 characters.")
    if not description:
        errors.append("Missing skill description.")
    if len(description) > 1024:
        errors.append(f"Description is {len(description)} characters (limit 1024).")

    for ref in REQUIRED_REFS:
        path = SKILL_DIR / "references" / ref
        if not path.is_file():
            errors.append(f"Missing reference: {path.relative_to(ROOT)}")
        elif not path.read_text(encoding="utf-8").strip():
            errors.append(f"Empty reference: {path.relative_to(ROOT)}")

    # Check every referenced markdown path exists.
    for md in [SKILL_MD, *sorted((SKILL_DIR / "references").glob("*.md"))]:
        content = md.read_text(encoding="utf-8")
        for rel in sorted(set(re.findall(r"(?:references|examples)/[A-Za-z0-9._-]+\.md", content))):
            target = SKILL_DIR / rel
            if not target.is_file():
                errors.append(f"Broken reference in {md.relative_to(ROOT)}: {rel}")

    # Basic hygiene checks on prose.
    for md in [SKILL_MD, *sorted((SKILL_DIR / "references").glob("*.md")), *sorted((SKILL_DIR / "examples").glob("*.md"))]:
        content = md.read_text(encoding="utf-8")
        if re.search(r"\b(TODO|TBD|lorem ipsum)\b", content, flags=re.IGNORECASE):
            errors.append(f"Unfinished marker in {md.relative_to(ROOT)}")
        if "year/umber" in content:
            errors.append(f"Known typo in {md.relative_to(ROOT)}")
        if not content.endswith("\n"):
            warnings.append(f"No trailing newline: {md.relative_to(ROOT)}")

    files = [
        SKILL_MD,
        *sorted((SKILL_DIR / "references").glob("*.md")),
        *sorted((SKILL_DIR / "examples").glob("*.md")),
    ]
    print(f"Skill: {name}")
    print(f"Description: {len(description)} characters")
    print(f"Markdown files checked: {len(files)}")
    print(f"Total characters: {sum(len(p.read_text(encoding='utf-8')) for p in files)}")
    for p in files:
        print(f"  {p.relative_to(SKILL_DIR)} ({len(p.read_text(encoding='utf-8').splitlines())} lines)")

    return report()


def report() -> int:
    if warnings:
        print("\nWarnings:")
        for warning in warnings:
            print(f"  - {warning}")
    if errors:
        print("\nErrors:")
        for error in errors:
            print(f"  - {error}")
        print("\nValidation failed.")
        return 1
    print("\nValidation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
