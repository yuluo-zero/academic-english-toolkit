#!/usr/bin/env python3
"""Check that dist/academic-english-toolkit.zip matches the current skill directory.

This compares entry names and bytes, so it is independent of the Python/zlib
version that produced the zip. It does not require the zip to be byte-identical.
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "academic-english-toolkit"
ZIP_PATH = ROOT / "dist" / "academic-english-toolkit.zip"


def main() -> int:
    if not ZIP_PATH.is_file():
        print(f"Missing {ZIP_PATH}")
        return 1

    expected = {
        path.relative_to(SKILL_DIR).as_posix(): path
        for path in SKILL_DIR.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    }
    with zipfile.ZipFile(ZIP_PATH) as archive:
        names = set(archive.namelist())
        missing = sorted(set(expected) - names)
        extra = sorted(names - set(expected))
        mismatched = sorted(
            name
            for name in names & set(expected)
            if archive.read(name) != expected[name].read_bytes()
        )

    if "SKILL.md" not in names:
        missing.insert(0, "SKILL.md")

    if missing or extra or mismatched:
        if missing:
            print("Missing from zip:", ", ".join(missing))
        if extra:
            print("Extra in zip:", ", ".join(extra))
        if mismatched:
            print("Content differs:", ", ".join(mismatched))
        return 1

    print(f"Zip contents match skill directory ({len(names)} files).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
