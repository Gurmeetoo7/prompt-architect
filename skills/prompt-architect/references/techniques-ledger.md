# Techniques Ledger (the research base)

**Last refreshed: 2026-12-13**
**Refresh count: 1 (seed)**

This file is the skill's memory of what works. `SKILL.md` tells Claude how to build prompts; this file holds the evidence behind each rule and the list of things still being watched.

## How entries are graded

| Tier | Source type | Rule |
|---|---|---|
| A | Vendor documentation (Anthropic, OpenAI, Google) | Can go straight into the core blueprint |
| B | Named engineering/research writing from a lab or a cited study | Can go into the blueprint if it agrees with A, otherwise Watchlist |
| C | Practitioner blogs, roundups, secondary summaries | Watchlist only until confirmed by an A/B source or a test run |

Every entry carries: date added, source, tier, and status (Core / Watchlist / Retired). Paraphrase sources; never paste long passages.

## Core techniques

| # | Technique | Why it works / evidence | Source | Tier | Added |
|---|---|---|---|---|---|
| 1 | Colleague test: if a smart person with no context would be confused by the prompt, so will the model | Anthropic's stated "golden rule" for prompting | Anthropic prompting best practices | A | 2026-12-13 |
| 2 | Be explicit about output format, length, scope and constraints | Core guidance for current Claude models | Anthropic prompting best practices | A | 2026-12-13 |
| 3 | Wrap distinct content types in their own tags (instructions, context, input, examples) with consistent names | Reduces misreading when a prompt mixes instructions, data and examples | Anthropic prompting best practices | A | 2026-12-13 |
| 4 | Put long documents/data at the top, query and instructions after | Improves performance across models, especially with large inputs | Anthropic prompting best practices | A | 2026-12-13 |
| 5 | Include 3-5 examples when format or style matters; make them relevant and varied | Examples steer format and tone more reliably than description. Can also ask the model to critique or extend your example set | Anthropic prompting best practices | A | 2026-12-13 |
| 6 | Set a role in one sentence when it changes behavior or tone | Even a single sentence focuses behavior | Anthropic prompting best practices | A | 2026-12-13 |
| 7 | Match the prompt's own formatting style to the output you want | Removing markdown from the prompt reduces markdown in the response | Anthropic prompting best practices | A | 2026-12-13 |
| 8 | Newer models follow instructions more literally: ask explicitly for "above and beyond" depth, extra features or broader scope | Anthropic notes people used to the old go-the-extra-mile behavior must now request it | Anthropic guidance as relayed in a technique test write-up | B | 2026-12-13 |
| 9 | Control verbosity in the prompt, not with the effort setting alone | At least one current Claude model runs longer by default and effort changes don't reliably shorten visible output | Anthropic prompting best practices (model-specific page) | A | 2026-12-13 |
| 10 | Treat prompting as context engineering: curate what the model sees (instructions, retrieved docs, tool output, memory), aim for the "right altitude" (specific enough to guide, not brittle step scripts) | Anthropic describes context engineering as the natural progression of prompt engineering | Anthropic engineering blog | B | 2026-12-13 |
| 11 | Tell the model what to do when it doesn't know, is blocked, or the task is ambiguous | Prevents guessing and silent invention | Context-engineering guidance (secondary) | C → promoted by agreement with #10 | 2026-12-13 |

## Model notes (volatile: re-check at build time if older than 60 days)

- **Claude (current family incl. Fable/Mythos 5.x, Opus 5.x, Sonnet 5.x, Haiku 5.x):** best with XML-style tags; each model has its own prompting page covering effort levels, verbosity, progress updates and instruction following. Read the page for the specific model when the user names one. (Tier A)
- **Reasoning / extended-thinking models (any vendor):** skip explicit "think step by step"; control reasoning depth with the effort/thinking setting instead. Standard models on hard tasks still benefit from chain-of-thought. (Tier C, consistent with vendor movement toward effort dials; confirm on next refresh)
- **OpenAI models:** lean on system/developer message hierarchy; GPT-5-era models infer intent well from short prompts. (Tier C)
- **Gemini:** shorter, more direct prompts with tight output-format contracts; placement of content matters more with very large context windows. (Tier C)
- **Structured output:** when a program consumes the answer, prefer API-level schema enforcement over asking nicely for JSON; put any "reasoning" field before the "answer" field so the model reasons before committing. (Tier C)
- Model names and versions change monthly. Never hardcode a model name into a user's reusable prompt; use a `[MODEL]` variable or leave it out.

## Watchlist (unconfirmed or conflicting, test before promoting)

| Item | Why it's here | Source | Tier | Added |
|---|---|---|---|---|
| Context rot: model performance degrades unpredictably as input length grows | Cited from a practitioner article referencing a research report; suggests keeping context lean and curated. Verify against the original report | Practitioner guide citing Chroma research | C | 2026-12-13 |
| Reasoning depth is now a dial (effort setting), not a phrase in the prompt | Appears across several 2026 roundups; consistent with vendor docs listing effort levels per model, but exact guidance varies by model | Practitioner roundups + vendor model pages | C/A mixed | 2026-12-13 |
| Specific accuracy numbers for JSON mode vs structured outputs | Quoted secondhand without a primary source; do not repeat the figures | Roundup article | C | 2026-12-13 |

## Retired / de-emphasized

| Item | Reason | Date |
|---|---|---|
| Generic "you are a world-class expert" role stacking | Adds length without changing output; keep a role only if it changes behavior (see #6) | 2026-12-13 |
| Blanket "think step by step" on every prompt | Redundant or counterproductive on reasoning/extended-thinking models | 2026-12-13 |

## Refresh log

| Date | What changed | Sources checked |
|---|---|---|
| 2026-12-13 | Initial seed: 11 core, 3 watchlist, 2 retired | Anthropic prompting best practices and model pages, Anthropic engineering blog on context engineering, six 2026 practitioner roundups |
