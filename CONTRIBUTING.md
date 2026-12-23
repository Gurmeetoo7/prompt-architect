# Contributing

Contributions from people who aren't developers are welcome. Real experience of a job matters more here than code.

## Ways to help

| Contribution | What to change |
|---|---|
| Test a template | Its `tested_on` line, with results in the pull request |
| Add a template | One new file in `skills/prompt-architect/templates/` |
| Translate a template | A copy with the language code at the end of the name, such as `support-reply-draft-hi.md` |
| Improve the ledger | One entry in `references/techniques-ledger.md`, with a link to the source |
| Improve the tooling | `scripts/` and `tests/`, standard library only |

## In the browser

1. Open the `templates` folder on GitHub and choose **Add file > Create new file**.
2. Copy the layout of an existing template.
3. Choose **Propose changes**, then open a pull request.

An automatic check reads the file and says in plain words if something is missing.

## On your computer

```
python scripts/validate.py
python -m unittest discover tests
```

The web page is built from the templates, so a new template appears there once it is merged. To see the page yourself, run `python scripts/build_site.py` and open `dist/site/index.html`. Sample details for a template go in `site/examples.json` and are optional.

## Template rules

- It solves one task that you, or someone you know, actually does.
- Every `[VARIABLE]` in the prompt is listed under **Variables**.
- It says what the AI should do when information is missing.
- **Known weak spot** is honest about where it fails.
- `tested_on` names the model and month, such as `Claude Sonnet, 2027-01`, or says `untested`.
- It is your own work or freely licensed, and contains no confidential, client or personal data.

Templates that deceive people, collect personal data or work around an AI tool's safety rules are not accepted.

## Testing a template

Run it on three different inputs, including one with missing information. Use invented or anonymised data. In the pull request, say which model you used, what worked and what didn't. A failed test is as useful as a passed one.

## Ledger rules

Link the original source, summarise it in your own words, and give it a tier using the grading table at the top of the ledger. Vendor documentation and named research can support a core rule. Blog posts go on the watchlist.

## Review

A maintainer reviews each pull request for usefulness, clarity and safety. Small, single-purpose pull requests are quickest to review. Splitting one change into many to raise a contribution count is not accepted.

By contributing, you agree that your work is released under the MIT licence. Please follow the [code of conduct](CODE_OF_CONDUCT.md).
