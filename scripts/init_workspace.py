#!/usr/bin/env python3
"""Create a minimal second-brain folder structure."""

from __future__ import annotations

import argparse
from pathlib import Path


DEFAULT_AREAS = [
    "Personal",
    "Work",
    "Finance",
    "Relationships",
    "Life",
    "Learning",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a minimal second-brain workspace. This script only creates folders and template files."
    )
    parser.add_argument("root", help="Target folder for the second-brain workspace.")
    parser.add_argument(
        "--area",
        action="append",
        dest="areas",
        help="Area name to create. Can be repeated. Defaults to common areas.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite README.md and Tasks.md if they already exist.",
    )
    return parser.parse_args()


def write_if_missing(path: Path, content: str, overwrite: bool) -> None:
    if path.exists() and not overwrite:
        return
    path.write_text(content, encoding="utf-8")


def area_readme(area: str) -> str:
    return f"""# {area}

## What This Area Is For

Use this area to collect the current best answer, references, and tasks for {area}.

## How To Use

```text
README.md = entry point
Content/ = current knowledge and references
Tasks.md = unresolved work
Archive/ = old sources and absorbed drafts
```

## Review Status

```text
Codex self-check:
User review:
Confirmed:
```
"""


def tasks_template() -> str:
    return """# Tasks

## Current Area Tasks

| Status | Task | Source | Notes |
|---|---|---|---|
| todo |  |  |  |

## Review / Merge Later

| Status | Item | Why pending | Target |
|---|---|---|---|
| todo |  |  |  |
"""


def main() -> int:
    args = parse_args()
    root = Path(args.root).expanduser().resolve()
    areas = args.areas or DEFAULT_AREAS

    (root / "00_Inbox").mkdir(parents=True, exist_ok=True)
    (root / "20_Areas").mkdir(parents=True, exist_ok=True)
    (root / "90_Archive").mkdir(parents=True, exist_ok=True)

    for source in ["AppleNotes", "Obsidian", "Bookmarks", "LocalFiles"]:
        (root / "00_Inbox" / source).mkdir(parents=True, exist_ok=True)

    for area in areas:
        area_root = root / "20_Areas" / area
        (area_root / "Content").mkdir(parents=True, exist_ok=True)
        (area_root / "Archive").mkdir(parents=True, exist_ok=True)
        write_if_missing(area_root / "README.md", area_readme(area), args.overwrite)
        write_if_missing(area_root / "Tasks.md", tasks_template(), args.overwrite)

    print(f"Created second-brain workspace at: {root}")
    print("Next step: put one source into 00_Inbox, then classify it into 20_Areas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
