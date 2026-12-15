#!/usr/bin/env python3
"""Build dist/academic-english-toolkit.zip from the skill directory.

The zip root contains SKILL.md, references/, examples/, LICENSE.md, and NOTICE.md.
Entries use a fixed timestamp so repeated builds are byte-identical.
"""

from __future__ import annotations

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "academic-english-toolkit"
DIST_DIR = ROOT / "dist"
ZIP_PATH = DIST_DIR / "academic-english-toolkit.zip"
FIXED_TIME = (2020, 1, 1, 0, 0, 0)


def main() -> None:
    files = sorted(
        path
        for path in SKILL_DIR.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    )
    if not files:
        raise SystemExit(f"No files found in {SKILL_DIR}")

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP_PATH, "w") as archive:
        for path in files:
            info = zipfile.ZipInfo(
                path.relative_to(SKILL_DIR).as_posix(),
                date_time=FIXED_TIME,
            )
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())

    print(f"Wrote {ZIP_PATH.relative_to(ROOT)} with {len(files)} files.")
    print("Root entry present:", "SKILL.md" in zipfile.ZipFile(ZIP_PATH).namelist())


if __name__ == "__main__":
    main()
