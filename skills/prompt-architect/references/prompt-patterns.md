# Prompt Patterns by Task Type

Use these as starting skeletons inside the build loop. Always adapt; delete sections that add nothing. Variables go in `[BRACKETS]`.

## Contents
1. Writing and content
2. Analysis and decisions
3. Research
4. Extraction, classification, structured output
5. Coding
6. System / agent prompts
7. Image prompts
8. Improving an existing prompt (IMPROVE mode)

---

## 1. Writing and content
Key levers: audience, voice samples, length, what to avoid, format of the finished piece.
```
<context>[Who reads this, where it will be published, what they should do or feel afterwards]</context>
<voice_samples>[2-3 pieces of the user's real writing, if available]</voice_samples>
<task>Write [FORMAT] about [TOPIC] with this single main point: [POINT]. Open with [HOOK TYPE]. Use [CONCRETE DETAIL/ANECDOTE] as the backbone.</task>
<constraints>[LENGTH]. Match the voice samples. Avoid [PHRASES/CLICHES]. Plain sentences over buzzwords.</constraints>
<output_format>[Exact structure, e.g., headline + 3 short paragraphs + one-line CTA]</output_format>
```
Tip: without voice samples, ask for 2 variants with different tones instead of one guess.

## 2. Analysis and decisions
Key levers: the decision being made, criteria, what evidence exists, what a recommendation must include.
```
<context>[Decision to be made, who makes it, constraints, deadline]</context>
<input>[Data / documents]</input>
<task>Analyze the input against these criteria: [CRITERIA, ranked]. Give a recommendation, the strongest argument against it, and what evidence would change your mind.</task>
<output_format>Recommendation (2 lines) → key evidence → risks → next steps with owners.</output_format>
<when_unsure>List missing information separately instead of guessing; label every assumption.</when_unsure>
```

## 3. Research
Key levers: scope, source quality bar, recency, how to handle conflicting sources, citation format.
```
<task>Research [QUESTION]. Prioritize primary sources (official docs, filings, peer-reviewed work). Prefer material from the last [N] months unless history matters.</task>
<constraints>Separate verified facts from claims that only one source makes. Note disagreements between sources. Paraphrase; short quotes only.</constraints>
<output_format>Answer first, then evidence table (claim | source | date | confidence), then open questions.</output_format>
```

## 4. Extraction, classification, structured output
Key levers: exact schema, field definitions, what to do with missing values, 3-5 examples incl. edge cases.
```
<task>Extract [FIELDS] from each [ITEM]. If a field is absent, return null; never infer.</task>
<schema>[JSON schema or field list with types and allowed values]</schema>
<examples>[3-5 inputs with correct outputs, including one ambiguous case]</examples>
<output_format>Return only valid JSON matching the schema. Put any "reasoning" field before the "answer" field.</output_format>
```
When a program consumes the output, recommend schema enforcement at the API level over relying on the prompt alone.

## 5. Coding
Key levers: environment, constraints, definition of done, tests, scope limits.
```
<context>[Language/framework/versions, existing code conventions, repo layout if relevant]</context>
<task>[Specific change]. Done means: [observable criteria / tests passing].</task>
<constraints>Touch only [FILES/AREAS]. Keep existing style. No new dependencies unless unavoidable; if needed, say why.</constraints>
<output_format>Short plan → code → how to verify. Flag anything you were unsure about.</output_format>
```

## 6. System / agent prompts (Projects, custom GPTs/Gems, agents)
Key levers: purpose, boundaries, behavior under uncertainty, tool use, tone, output defaults. Aim for the "right altitude": firm on what must never happen, flexible on how to get there.
```
<purpose>What this assistant exists to do and for whom</purpose>
<knowledge_and_context>Standing facts it should always know</knowledge_and_context>
<behavior>How it should work (principles with reasons, not a script of steps)</behavior>
<boundaries>What it must not do, and what to say instead</boundaries>
<when_unsure>Ask one clarifying question if X; otherwise state assumptions and proceed; escalate when Y</when_unsure>
<output_defaults>Format, length, tone defaults the user can override</output_defaults>
```
Include 2-3 example exchanges for tone-sensitive assistants. Keep it under what a new hire would actually read.

## 7. Image prompts
Key levers: subject, setting, style/medium, composition, lighting, mood, aspect ratio, what to exclude. Image tools vary a lot by model, so check current guidance for the named tool before finalizing.
```
[Subject doing action] in [setting], [style/medium], [composition/camera], [lighting], [mood], [color palette], aspect ratio [X:Y]. Exclude: [unwanted elements].
```

## 8. Improving an existing prompt (IMPROVE mode)
Diagnose against this checklist and name only the top three failures:
1. Missing context (why, audience, success criteria)
2. Vague words with no measurable meaning
3. No output format or length
4. Instructions buried under long input (move input above the task)
5. Negative-only rules ("don't do X") with no alternative
6. No handling for unknowns
7. Examples missing where style matters, or examples too similar to each other
8. Outdated tricks (blanket "think step by step", role stacking)

Then return: the three problems → the rewritten prompt → what changed and why, in two lines.
