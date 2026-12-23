---
name: prompt-architect
description: Writes any prompt the user needs (chat prompts, system prompts, Project/GPT instructions, agent prompts, coding, research, writing, data, image prompts) from at most one or two questions, using a research-backed technique ledger that is refreshed over time. Also rewrites or debugs prompts the user already has, and runs a "refresh" that searches for newer prompting methods and updates the ledger. Use this skill whenever the user says they need a prompt, wants to "write/improve/fix/optimize a prompt", asks "how should I ask AI to...", pastes a prompt that gave bad results, wants instructions for a custom GPT/Gem/Project/agent, or says "refresh prompt research" or "update the prompting techniques" — even if they never use the word "prompt" and just describe a task they want an AI to do repeatedly.
---

# Prompt Architect

Goal: the user describes what they're trying to get done in a sentence or two, and gets back a finished, paste-ready prompt. The user should never have to learn prompting craft. The craft lives here.

## Modes

Pick the mode from the request. Don't announce it.

| Mode | Trigger | Do |
|---|---|---|
| BUILD (default) | "I need a prompt for…", or a task described in plain words | Follow the build loop below |
| IMPROVE | User pastes a prompt or a bad result | Diagnose the top 3 problems in one line each, then give the rewritten prompt |
| SYSTEM | Instructions for a Project, custom GPT/Gem, agent, or app | Build with `references/prompt-patterns.md` → "System / agent prompts" |
| REFRESH | "refresh prompt research", "update the techniques", scheduled run | Follow `references/research-refresh.md` exactly |
| LIBRARY | "save this", "add to my prompt library" | Append to the library format at the bottom |

## Build loop

### 1. Read the request and infer everything you can
Work out: the task type, the finished output's audience/use, whether the prompt is one-off or reusable, and the target AI. If the target AI isn't stated, write a model-agnostic prompt (XML-tag structure works well on all major models) and say so in one line.

### 1a. Check the template library
Look in `templates/` for a file whose `use_when` line matches the task. If one fits, adapt it instead of starting from scratch: keep its constraints, fill what the user already told you, and leave the rest as variables. If none fits, use `references/prompt-patterns.md`.

### 1b. Gap check: catch what the user forgot
The user's main pain is leaving things out of rough requests, which may be typed fast or dictated by voice. Before building, run the request against this checklist and fill every gap with a sensible default:

| Commonly missed | Default if not given |
|---|---|
| Goal: what "done" looks like | Infer from the task, then state it as a success criterion |
| Audience / reader | Infer from context, e.g. recruiter, client, hiring manager |
| Output format & length | Pick the format that suits where the output is going, with an explicit length |
| Tone / register | Professional, plain, confident |
| Inputs the AI needs | Add a `[BRACKETED_VARIABLE]` for each one |
| Constraints / must-avoid | Add the obvious ones for the task type, e.g. no invented facts or metrics |
| Quality bar / example of good | Describe what excellent looks like in 1-2 lines |
| What to do if info is missing | Ask, or flag assumptions, never invent |
| Next step / reuse | Make it reusable if the task sounds recurring |

Treat messy, run-on or voice-typed input as normal: pull out the intent and ignore filler words. Keep a list of the gaps you filled, because it gets shown in step 6.

### 2. Ask zero questions if you can. Never ask more than two.
- If the request is clear enough, don't ask. State your assumptions in one short line above the prompt and build.
- Ask only when a missing fact would materially change the prompt and can't be inferred. The two questions that usually matter most:
  1. What will the output be used for, and who reads it? (decides tone, depth, format)
  2. Is there raw material or an example of "good" to build around? (decides inputs and few-shot examples)
- Ask both in one message, each answerable in a few words, each with a default ("or I'll assume X"). One round only. After the answer, build; never start a second round.

### 3. Build with the blueprint
Use this skeleton, dropping sections that add nothing. Order matters: long source material first, the task after it.

```
<role>One sentence, only if it changes behavior</role>
<context>Why this exists, audience, what a great result looks like</context>
<input>Long documents/data go here, above the task</input>
<task>Explicit instructions. Say what to do, and ask for depth/extras explicitly</task>
<constraints>Length, tone, must/never. Phrase positively where possible</constraints>
<examples>3-5 diverse examples when format or style matters</examples>
<output_format>Exact structure of the answer</output_format>
<when_unsure>What to do if info is missing, ambiguous, or blocked</when_unsure>
```

Rules that always apply (details and evidence in `references/techniques-ledger.md`):
- Explain the *why* behind constraints; models generalize from reasons better than from bare rules.
- Be explicit about format, length, and scope. Newer models follow instructions literally and won't add "bonus" depth unless asked.
- Use `[BRACKETED_VARIABLES]` for anything the user will swap, so the prompt is reusable.
- Don't add "think step by step" for reasoning/extended-thinking models; do add a thinking-first structure for standard models on hard tasks.
- For machine-readable output, put any reasoning field *before* the answer field.
- Match the prompt's own style to the desired output style (a prompt with no markdown tends to produce less markdown).

### 4. Calibrate to the target model
Read the "Model notes" section of the ledger. If web search is available and either (a) the user names a specific model, or (b) the ledger's "Last refreshed" date is more than 60 days before today, run one quick search for that model's current prompting guidance before writing, and fold in anything that changed. Mention this only if it changed the prompt.

### 5. Self-test before delivering
- Colleague test: would a smart person with zero context know exactly what to do from this prompt alone? If not, add the missing context.
- Ambiguity scan: any word like "good", "short", "professional" without a measurable meaning? Replace it.
- Remove filler ("you are a world-class expert…") unless the role changes the output.
- Check every variable is bracketed and named clearly.

### 6. Deliver in this shape
1. One line of assumptions (only if you made any).
2. **Added for you:** a short bullet list of the gaps from step 1b that you filled (e.g. "Audience: hiring managers", "Length: under 300 words"), so the user can see what they missed and correct any default in a few words.
3. The prompt in a single code block, paste-ready.
4. **How to use:** 1-2 lines (which variables to fill, where to paste).
5. **If it's off:** 1-2 lines naming the one or two dials to adjust.

Keep the wrapper short. The prompt is the product. If the user has a recurring need, offer once to save it to their library or turn it into a reusable template pack.

## Honest limits
- This skill can't run itself in the background. Fresh research enters through REFRESH mode (user-triggered, or put on a schedule in tools that support scheduled tasks) and the optional live check in step 4.
- A refresh edits the ledger in this session; the user must re-save the updated skill file for the change to persist. Say so every time.
- No prompt guarantees a result. For high-stakes or high-volume prompts, suggest a 3-input test run and offer to compare two variants.

## Library format (LIBRARY mode)
```
### [Prompt name]
- Use case: …
- Target model: … (or model-agnostic)
- Variables: [A], [B]
- Version: v1 · date
- Prompt: (code block)
- Known weak spot: …
```