#!/usr/bin/env python3
"""Create a read-only markdown inventory for local folders."""

from __future__ import annotations

import argparse
import os
from collections import Counter
from pathlib import Path


SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Scan local folders and print a markdown inventory. This script does not move or delete files."
    )
    parser.add_argument("paths", nargs="+", help="Folders or files to scan.")
    parser.add_argument("--max-depth", type=int, default=3, help="Maximum folder depth to scan. Default: 3.")
    parser.add_argument("--limit", type=int, default=120, help="Maximum sample files to list. Default: 120.")
    parser.add_argument("--include-hidden", action="store_true", help="Include hidden files and folders.")
    return parser.parse_args()


def is_hidden(path: Path) -> bool:
    return any(part.startswith(".") for part in path.parts if part not in {".", ".."})


def relative_depth(root: Path, path: Path) -> int:
    try:
        relative = path.relative_to(root)
    except ValueError:
        return 0
    return len(relative.parts)


def iter_files(root: Path, max_depth: int, include_hidden: bool):
    if root.is_file():
        yield root
        return

    for current, dirnames, filenames in os.walk(root):
        current_path = Path(current)
        depth = relative_depth(root, current_path)

        dirnames[:] = [
            name
            for name in dirnames
            if name not in SKIP_DIRS
            and depth < max_depth
            and (include_hidden or not name.startswith("."))
        ]

        if not include_hidden and is_hidden(current_path.relative_to(root) if current_path != root else Path(".")):
            continue

        for filename in filenames:
            if not include_hidden and filename.startswith("."):
                continue
            file_path = current_path / filename
            if relative_depth(root, file_path) <= max_depth + 1:
                yield file_path


def extension_label(path: Path) -> str:
    suffix = path.suffix.lower()
    return suffix if suffix else "[no extension]"


def main() -> int:
    args = parse_args()
    roots = [Path(path).expanduser().resolve() for path in args.paths]

    files = []
    missing = []
    for root in roots:
        if not root.exists():
            missing.append(root)
            continue
        files.extend(iter_files(root, args.max_depth, args.include_hidden))

    extension_counts = Counter(extension_label(path) for path in files)
    top_dirs = Counter()
    for path in files:
        parent = path.parent
        top_dirs[str(parent)] += 1

    print("# Source Scan Report")
    print()
    print("This is a read-only inventory. It does not move, rename, or delete files.")
    print()
    print("## Scanned Paths")
    print()
    for root in roots:
        status = "missing" if root in missing else "ok"
        print(f"- `{root}`: {status}")
    print()
    print("## Summary")
    print()
    print(f"- Total files found: {len(files)}")
    print(f"- Max depth: {args.max_depth}")
    print()

    print("## File Types")
    print()
    print("| Extension | Count |")
    print("|---|---:|")
    for extension, count in extension_counts.most_common():
        print(f"| `{extension}` | {count} |")
    print()

    print("## Top Folders")
    print()
    print("| Folder | Count |")
    print("|---|---:|")
    for folder, count in top_dirs.most_common(30):
        print(f"| `{folder}` | {count} |")
    print()

    print("## Sample Files")
    print()
    for path in sorted(files)[: args.limit]:
        print(f"- `{path}`")
    if len(files) > args.limit:
        print(f"- ... {len(files) - args.limit} more files not shown")
    print()

    print("## Suggested Next Step")
    print()
    print("Choose one folder or one source to review first. Do not reorganize everything in one pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
