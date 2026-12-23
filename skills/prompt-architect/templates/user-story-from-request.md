---
id: user-story-from-request
title: User stories from a stakeholder request
category: business-analysis
language: en
use_when: Turning an informal request into user stories with acceptance criteria
author: Gurmeetoo7
tested_on: untested
---

## Variables

- `[REQUEST]`: the stakeholder message, in their words
- `[PRODUCT_CONTEXT]`: what the product does and who uses it

## Prompt

```text
<context>
[PRODUCT_CONTEXT]
Developers and testers will work from these stories without having met the stakeholder.
</context>
<input>
[REQUEST]
</input>
<task>
State the underlying problem in one sentence. Then write the smallest set of user stories that solves it, each with 2 to 5 acceptance criteria.
</task>
<constraints>
Each story must be deliverable on its own.
Every criterion must be something a tester can mark pass or fail. Replace words such as "fast" or "easy" with a measurable condition, and mark any number you propose as "(proposed)".
Include at least one failure or edge case per story.
</constraints>
<output_format>
Problem: one sentence
For each story: "As a..., I want..., so that..." followed by Given/When/Then criteria
Questions for the stakeholder: at most 5, most important first
</output_format>
<when_unsure>
Put the gap in the questions list instead of inventing a requirement.
</when_unsure>
```

## Known weak spot

Large requests that are really several projects. Split the request first.
