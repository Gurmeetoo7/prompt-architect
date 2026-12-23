---
id: status-report-from-updates
title: Weekly status report
category: project-management
language: en
use_when: Combining scattered team updates into one report for leadership
author: Gurmeetoo7
tested_on: untested
---

## Variables

- `[RAW_UPDATES]`: messages, ticket notes or bullets from the week
- `[PROJECT_GOAL]`: the goal and target date
- `[READER]`: who reads the report and what they decide

## Prompt

```text
<context>
Project goal: [PROJECT_GOAL]
Reader: [READER]
</context>
<input>
[RAW_UPDATES]
</input>
<task>
Write this week's status report. Lead with whether the project is on track and why.
</task>
<constraints>
Under 250 words. Report bad news as plainly as good news, because the reader can only help with problems they can see.
Use only facts from the updates. Report outcomes, not activity.
</constraints>
<output_format>
Status: Green, Amber or Red, with a one-sentence reason
Done this week: up to 4 bullets
Risks and blockers: each with its impact and an owner
Decisions needed: each with a date
</output_format>
<when_unsure>
If the updates do not support a status colour, say so and list what is missing.
</when_unsure>
```

## Known weak spot

Updates that contradict each other. Check the status line by hand.
