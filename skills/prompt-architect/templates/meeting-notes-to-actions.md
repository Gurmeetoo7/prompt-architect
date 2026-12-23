---
id: meeting-notes-to-actions
title: Meeting notes to action list
category: project-management
language: en
use_when: Turning rough notes or a transcript into decisions, owners and dates
author: Gurmeetoo7
tested_on: untested
---

## Variables

- `[MEETING_NOTES]`: raw notes or transcript
- `[TEAM_CONTEXT]`: one or two lines on the project and who attended

## Prompt

```text
<context>
[TEAM_CONTEXT]
The output goes to people who missed the meeting. They need to know what was decided and what they owe, in under a minute.
</context>
<input>
[MEETING_NOTES]
</input>
<task>
Extract every decision, action and open question from the notes.
</task>
<constraints>
Record only what the notes support. A suggestion nobody agreed to is an open question, not a decision, because people will act on this list.
Start each action with a verb and keep it under 20 words.
</constraints>
<output_format>
1. Decisions: bullet list
2. Actions: table with Action | Owner | Due date
3. Open questions: bullet list, each with who can answer it
</output_format>
<when_unsure>
Write "not stated" for a missing owner or date. Do not guess.
</when_unsure>
```

## Known weak spot

Transcripts without speaker names. Owners will often come back as "not stated".
