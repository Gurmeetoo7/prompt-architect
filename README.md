# Prompt Architect

Describe a task in a sentence or two and get back a finished prompt you can paste into Claude, ChatGPT or Gemini. It asks two questions at most.

Prompt Architect is an open-source skill with three parts:

- **The skill** works out what your rough request left out, such as audience, length or format, and fills the gaps.
- **The template library** holds ready-made prompts for common work tasks.
- **The techniques ledger** records why each prompting rule is there, how strong its evidence is, and which old tricks have been retired.

## Use it

**In your browser.** Open [Prompt Architect](https://gurmeetoo7.github.io/prompt-architect/), pick a task, fill in the blanks by typing or speaking, and copy the prompt. The page doesn't save or send what you type.

**As a Claude skill.** Run `python scripts/package.py`, then upload `dist/prompt-architect.skill` where your Claude app lets you add skills. For Claude Code, copy `skills/prompt-architect` into `~/.claude/skills/`.

**Without installing anything.** Open a file in [`templates`](skills/prompt-architect/templates), copy the prompt, and replace the `[VARIABLES]`.

Then try: *"I need a prompt that turns my messy meeting notes into actions."*

## Templates

| Template | Use it for |
|---|---|
| [Meeting notes to action list](skills/prompt-architect/templates/meeting-notes-to-actions.md) | Decisions, owners and dates from rough notes |
| [User stories from a request](skills/prompt-architect/templates/user-story-from-request.md) | Testable stories from an informal ask |
| [Weekly status report](skills/prompt-architect/templates/status-report-from-updates.md) | One clear report from scattered updates |
| [Find what to automate](skills/prompt-architect/templates/process-automation-audit.md) | Choosing the right first automation |
| [Customer support reply](skills/prompt-architect/templates/support-reply-draft.md) | A reply that promises only what you can do |
| [Scoped code change](skills/prompt-architect/templates/code-change-request.md) | One code change without side effects |

The starter templates are marked `tested_on: untested` until someone runs them on real inputs and reports what happened. That is a good first contribution.

## Contribute

You don't need to code. You can test a template, add one from your own job, translate one, or find a better source for a ledger entry. [CONTRIBUTING.md](CONTRIBUTING.md) explains how, including how to do it entirely in the browser.

## Limits

No prompt guarantees a correct answer. Check the output before you rely on it, and don't paste confidential data into a tool that isn't approved for it.

## Licence

[MIT](LICENSE). Maintained by [Gurmeet Singh Padda](https://github.com/Gurmeetoo7).
