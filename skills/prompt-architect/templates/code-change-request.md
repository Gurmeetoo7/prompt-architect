---
id: code-change-request
title: Scoped code change
category: coding
language: en
use_when: Asking an AI coding tool for one specific change without side effects
author: Gurmeetoo7
tested_on: untested
---

## Variables

- `[CHANGE]`: what should be different afterwards
- `[PROJECT_CONTEXT]`: language, framework, versions and conventions
- `[DONE_MEANS]`: tests or behaviour that prove it works
- `[ALLOWED_FILES]`: files or folders that may be edited

## Prompt

```text
<context>
[PROJECT_CONTEXT]
</context>
<task>
Make this change: [CHANGE]
Done means: [DONE_MEANS]
</task>
<constraints>
Edit only: [ALLOWED_FILES]. If the change needs another file, stop and explain why.
Match the existing style. Add no dependency without asking.
Do not weaken or delete a test to make it pass.
</constraints>
<output_format>
A plan of up to 5 lines, the change, then the commands to verify it and their actual results.
</output_format>
<when_unsure>
Read the relevant code before assuming. If two readings of the request lead to different changes, ask one question.
</when_unsure>
```

## Known weak spot

Changes that cross several services. Break them up first.
