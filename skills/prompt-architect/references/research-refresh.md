# Research Refresh Procedure

Run this when the user says "refresh prompt research", "update the techniques", or when a scheduled task triggers it. Suggest a refresh roughly monthly, and sooner after a major model release.

## What a refresh must achieve
Find what is new or changed in prompting practice, grade it, and update `references/techniques-ledger.md`, without letting unverified claims into the core rules.

## Steps

1. **Read** `references/techniques-ledger.md` fully. Note the "Last refreshed" date and every Watchlist item.
2. **Search, using today's actual date in queries.** Run each of these as a separate search (standard mode first; use extended only if results are thin or stale):
   - The vendor prompting pages: Anthropic prompting best practices and the page for each current model; OpenAI prompting guidance for its current models; Google Gemini prompting strategies.
   - Anthropic engineering/research posts on context engineering, agents, and skills.
   - "prompt engineering" + the current year and + "what changed" / "what stopped working".
   - Research papers or evaluations on prompting methods from the last 3-6 months (reasoning effort, few-shot, structured output, prompt injection defense, long-context degradation).
   - Any model released since the last refresh date: search "[model] prompting guide".
3. **Fetch the primary page** (vendor docs or the original paper) for anything that looks important, rather than relying on snippets or on another writer's summary.
4. **Diff against the ledger.** For each finding, classify as: NEW, CONFIRMS existing entry, CHANGES existing entry, CONTRADICTS existing entry, or NOISE (marketing, templates for sale, rehashes).
5. **Grade and place:**
   - Tier A/B and consistent with the ledger → add to Core.
   - Tier C → add to Watchlist with the source. If a Watchlist item is now backed by an A/B source, promote it.
   - Contradicted or no longer true → move to Retired with the reason and date.
   - Anything model-specific goes in "Model notes", never in the core rules.
6. **Test before promoting anything that changes the build rules** (the blueprint or the always-apply rules in SKILL.md): write one prompt both ways for the same task and compare outputs. Report the comparison honestly; if the difference is small or unclear, leave it on the Watchlist.
7. **Update the ledger.** Set "Last refreshed" to today, increment "Refresh count", add a row to the Refresh log with the sources checked.
8. **Update SKILL.md only if** a Core change alters the blueprint or the always-apply rules. Keep it under 500 lines.
9. **Report to the user** in this shape:
   - What was added, changed, retired (one line each)
   - What is on the Watchlist and why
   - One line on any rule that now behaves differently when building prompts
   - A plain reminder: the updated skill files must be re-saved for the change to persist beyond this session

## Quality rules
- Paraphrase sources. Short quotes only, under 15 words, one per source.
- Don't repeat statistics that only appear secondhand.
- Prefer many specific, dated entries over vague slogans.
- Never delete the refresh log.
- If search is unavailable, say so and stop; do not fill the ledger from memory.

## Scheduling
This skill cannot trigger itself. In tools that support scheduled tasks, set a monthly task with the instruction: "Run the prompt-architect REFRESH procedure and send me the summary." Otherwise, run it manually.
