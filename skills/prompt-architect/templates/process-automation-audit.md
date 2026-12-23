---
id: process-automation-audit
title: Find what to automate in a process
category: operations
language: en
use_when: Deciding which steps of a manual process suit automation or AI
author: Gurmeetoo7
tested_on: untested
---

## Variables

- `[PROCESS_STEPS]`: the steps as done today, with rough time and frequency
- `[TOOLS]`: software already in use
- `[LIMITS]`: budget, privacy or approval limits

## Prompt

```text
<context>
Tools in use: [TOOLS]
Limits: [LIMITS]
The reader owns the process and is not a developer.
</context>
<input>
[PROCESS_STEPS]
</input>
<task>
Sort every step into: remove, automate with fixed rules, assist with AI plus human review, or keep manual. Then recommend the single best step to start with.
</task>
<constraints>
Prefer removing a step to automating it, and fixed rules to AI when both would work, because they are cheaper to run and easier to check.
Keep a human approval on any step that spends money, contacts a customer or cannot be undone.
Calculate time saved only from the figures given, and show the calculation.
</constraints>
<output_format>
Table: Step | Category | Reason | What could go wrong
Then: first step to automate, how to test it on 10 real cases, and when to stop
</output_format>
<when_unsure>
List the missing facts that would change the recommendation.
</when_unsure>
```

## Known weak spot

Undocumented exceptions. Ask the person who does the work to check the table.
