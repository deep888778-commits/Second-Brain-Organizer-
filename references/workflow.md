# Workflow

Use this workflow when the user wants to turn scattered sources into a second brain.

## 0. Define the End State

Start with a short definition:

```text
This system is for:
1. saving classified knowledge
2. reusing repeated workflows
3. clarifying current priorities
```

Then define the current pass:

```text
Output: what will exist after this pass
Success: what must be true
Inputs: which source or area is included
Limits: what must not be touched
```

## 1. Inventory Before Moving

List all sources first:

```text
Apple Notes
Obsidian
browser bookmarks
video favorites
saved articles
local documents
downloads
Reminder
Calendar
```

Do not import everything at once.

For local folders, use:

```bash
python3 scripts/scan_sources.py ~/Documents ~/Downloads --max-depth 2 --limit 80
```

## 2. Choose One Unit of Work

Pick one of:

```text
one source, such as Apple Notes
one area, such as Health or Work
one messy folder
```

Avoid mixing source cleanup, taxonomy design, task migration, and final writing in the same pass.

## 3. Triage

For each item:

```text
keep: useful and belongs in a known area
merge: duplicates or overlaps with existing content
move: belongs to another area
archive: old source, obsolete draft, or already absorbed material
delete candidate: clearly empty, broken, or useless
```

Do not delete user files without confirmation.

## 4. Classify by Future Use

Ask:

```text
When would the user look for this?
What decision or action does it support?
Which personal advisor would use it?
```

Examples:

```text
medicine inventory -> Health
outfit inventory -> Appearance
interview notes -> Work / Interview
investment memo -> Finance / Company Research
travel plan -> Life / Travel
```

## 5. Deduplicate by Body Content

Do not trust titles alone.

Compare:

```text
same body, different title -> merge or archive duplicate
same topic, different conclusions -> create one current answer and archive old drafts
same source, partial excerpt -> keep the complete version active
```

## 6. Create the Area Entry

Each area should have:

```text
README.md: how to use this area
Content/: current knowledge and references
Tasks.md: unresolved work
Archive/: old sources, duplicates, absorbed drafts
```

An area is useful when it can answer:

```text
What is my current state?
What resources do I have?
How should I judge this?
What should I do next?
What should I stop, continue, buy, learn, or ask for help?
```

## 7. Human Review

End every pass with:

```text
Codex self-check passed
Waiting for user review
User confirmed
```

The user review should be small:

```text
Open this file/folder
Check these 3-5 questions
Reply with corrections or confirm
```

## 8. Task Integration Comes Later

Do not import Reminder or Calendar too early.

Use:

```text
documents = context and judgment
Reminder = actions to execute
Calendar = fixed-time events
```

Only create reminders after the area method is stable.
