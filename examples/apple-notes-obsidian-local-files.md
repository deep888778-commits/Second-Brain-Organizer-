# Example: Apple Notes + Obsidian + Local Files

## Situation

The user has:

```text
Apple Notes: temporary ideas and personal reflections
Obsidian: older methodology notes
Local files: documents, screenshots, project material
Reminder: many tasks, not yet imported
Calendar: fixed-time events, not yet imported
```

## Recommended Order

```text
1. Create 00_Inbox, 20_Areas, 90_Archive.
2. Export or copy Apple Notes into 00_Inbox/AppleNotes.
3. Classify Apple Notes by area.
4. Merge Obsidian notes into the same areas.
5. Clean existing 20_Areas before importing local files.
6. Pre-scan local files with scripts/scan_sources.py.
7. Move local files into the right areas or projects.
8. Only after area methods are stable, map Reminder and Calendar.
```

## Example Area Structure

```text
20_Areas/
├── Personal/
│   ├── README.md
│   ├── Content/
│   ├── Tasks.md
│   └── Archive/
├── Work/
├── Finance/
├── Relationships/
└── Life/
```

## Example Review Prompt

```text
Use $second-brain-organizer to review 20_Areas/Work.
Check whether files are classified by use case, whether duplicated notes should be merged, and which folder I should manually review.
Do not import local files yet.
```
