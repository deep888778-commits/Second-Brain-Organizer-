---
name: second-brain-organizer
description: Use when a user wants to organize scattered personal knowledge sources such as Apple Notes, Obsidian, browser bookmarks, Bilibili or YouTube favorites, WeChat saved articles, local folders, downloads, documents, reminders, or calendars into a domain-based second brain. Helps inventory sources, classify by future use, deduplicate by content, merge conflicting notes into one current answer, create area README/content/task/archive structures, and produce human review checkpoints.
---

# Second Brain Organizer

## Goal

Turn scattered personal information into a usable second brain.

The result should help the user:

```text
1. save classified knowledge
2. reuse repeated workflows
3. clarify current priorities
```

## Core Rule

Classify by future use, not by source.

Sources such as Apple Notes, Obsidian, bookmarks, videos, local files, Reminder, and Calendar are inputs. They should not become the final browsing structure.

## First Move

Before moving many files, define:

```text
Output: what should exist after this pass?
Success: how will the user verify it?
Inputs: which source or area is being processed?
Limits: what must not be touched?
```

If the user asks to continue, first summarize current status, then proceed.

## Standard Structure

Use a small structure first:

```text
00_Inbox/
20_Areas/
90_Archive/
```

Each area should converge toward:

```text
AreaName/
├── README.md
├── Content/
├── Tasks.md
└── Archive/
```

Use the user's existing language, folder names, and numbering conventions when present.

## Workflow

1. Inventory sources before importing.
2. Process one source or one area at a time.
3. Remove obvious junk only when safe.
4. Deduplicate by body content, not just title.
5. Classify by area and use case.
6. Merge similar or conflicting notes into one current answer.
7. Move old drafts and sources to archive.
8. Record unresolved gaps in `Tasks.md`.
9. Provide a review entry for the user.

For the detailed workflow, read `references/workflow.md`.

## Cross-Area Rule

When processing one area and finding content that belongs elsewhere:

```text
1. Move it to the correct area.
2. If the target area is already mature, put it in that area's Archive.
3. Add a review/merge task to the target area's Tasks.md.
4. Do not keep a duplicate in the current area.
5. Return to the current area.
```

For classification principles, read `references/classification-principles.md`.

## Current Best Answer Rule

Active documents should contain the current best answer.

Do not keep multiple conflicting frameworks in the active reading path just to preserve history. Archive old versions and record unresolved conflicts in `Tasks.md`.

## Human Review

Never call an area simply done.

Use:

```text
Codex self-check passed
Waiting for user review
User confirmed
```

Each delivery must include:

```text
what was checked
which file or folder the user should review
which questions the user should use
```

Use `templates/area-review.md` for review reports.

## Tasks and Calendar Boundary

Documents store context, reasoning, and decision rules.

Use Reminder only for actions that need execution. Use Calendar only for fixed-time events. Do not import all tasks until the knowledge structure is stable.

## Scripts and Templates

Use `scripts/init_workspace.py` when the user needs a new folder structure.

Use `scripts/scan_sources.py` to inventory local folders before moving files.

Use templates when creating repeatable artifacts:

```text
templates/source-inventory.md
templates/area-readme.md
templates/area-review.md
templates/tasks.md
```

## Output Style

Keep responses short and practical:

```text
Current status
What changed
What to review
Next step
```

Avoid long theory unless the user asks for it.
