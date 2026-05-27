---
name: second-brain-organizer
description: Use when a user wants to organize scattered personal knowledge sources such as Apple Notes, Obsidian, browser bookmarks, Bilibili/YouTube favorites, WeChat saved articles, local folders, downloads, documents, reminders, or calendars into a domain-based second brain. Helps classify by use case, deduplicate, merge conflicting notes into one current answer, create area folders, README/task/archive files, and produce a human-reviewable workflow.
---

# Second Brain Organizer

## Purpose

Help a user turn scattered notes, bookmarks, local files, and task sources into a usable second brain.

The goal is not to collect more files. The goal is:

```text
保存分类知识
沉淀可复用工作流
梳理当前工作重心
```

## Core Rule

Classify by future use, not by source.

Do not organize like this:

```text
AppleNotes/
Obsidian/
BrowserBookmarks/
LocalFiles/
```

Organize like this:

```text
20_Areas/Health/
20_Areas/Work/
20_Areas/Finance/
20_Areas/Life/
```

The source can be recorded inside the document, but it should not be the final browsing path.

## Standard Folder Shape

Use a small structure first:

```text
00_Inbox/
20_Areas/
90_Archive/
```

Each area should eventually look like:

```text
AreaName/
├── README.md
├── Content/
├── Tasks.md
└── Archive/
```

Use numbered subfolders when order matters:

```text
Content/
├── 01_CoreDirection/
├── 02_Methods/
└── 03_References/
```

## Workflow

### 1. Define the end state

Before moving many files, define what the system is for.

Minimum answer:

```text
What knowledge should be saved?
What repeated workflows should be reusable?
What tasks or priorities should become clearer?
```

### 2. Inventory sources

List sources before importing:

```text
Apple Notes
Obsidian
browser bookmarks
video favorites
saved articles
local folders
downloads
documents
reminders
calendar
```

Do not ingest everything at once.

### 3. Process one source or one area at a time

Recommended order:

```text
1. Import into Inbox
2. Remove obvious junk
3. Deduplicate
4. Classify by area and use case
5. Move into area folders
6. Produce a short review document
7. Ask for human review
```

If an existing area is messy, clean the current `20_Areas` first before importing new local files.

### 4. Merge into one current answer

When multiple notes say similar things, do not keep all versions in active view.

Use this rule:

```text
Active document = current best answer
Archive = old sources and superseded drafts
Tasks.md = unresolved gaps and conflicts
```

If a new source conflicts with an old answer, identify the conflict and write one updated answer for review.

### 5. Handle cross-area material

When organizing one area and finding content that belongs elsewhere:

```text
1. Move it to the correct area.
2. If that area already has a mature main document, put the source in that area's Archive.
3. Add a "review/merge this source" task to that area's Tasks.md.
4. Do not keep a duplicate in the current area.
5. Return to the current area.
```

This prevents endless context switching while keeping sources from becoming trash.

### 6. Turn mature areas into advisors

An area is not mature just because files are classified.

A mature area should answer:

```text
What is my current state?
What resources do I already have?
How should I judge this problem?
What should I do next?
When should I stop, continue, buy, learn, or ask for help?
```

Examples:

```text
Health = family doctor + medicine cabinet manager
Fitness = personal trainer + nutrition coach
Appearance = skincare + wardrobe advisor
Career = career direction + interview advisor
Finance = investment decision advisor
```

### 7. Separate knowledge from tasks

Keep background and judgment in documents.

Use reminders only for actions that need execution:

```text
Document = context, reasoning, decision rules
Reminder = specific action to do
Calendar = action with a fixed time
```

Do not import all reminders too early. First stabilize the knowledge structure, then align tasks.

## Acceptance States

Never call an area simply "done" without review.

Use three states:

```text
Codex self-check passed
Waiting for user review
User confirmed
```

For each delivery, provide:

```text
What was checked
Which file/folder the user should review
What questions the user should use for review
```

## Output Style

Keep outputs short and practical.

Prefer:

```text
Current status
What changed
What to review
Next step
```

Avoid long theory unless the user asks.

## Boundaries

Do not delete or overwrite user files without explicit confirmation.

Do not treat source folders as the final home.

Do not create many process reports. Keep one current entry point and archive old reports.

Do not immediately deep-clean another area every time a cross-area source is found. Move it, record the merge task, and return to the current area.

## Test Prompts

Use these to test the skill:

```text
Help me organize my Apple Notes and Obsidian into a second brain.
I have browser bookmarks, local folders, and notes. How should I classify them?
Clean this area folder and tell me what should be merged, archived, or moved.
I found skincare notes inside my work folder. What should I do?
Create a review checklist so I can confirm this area is actually usable.
```
