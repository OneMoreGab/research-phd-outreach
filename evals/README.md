# Evals (roadmap stub)

Nothing here runs yet. This directory is reserved for **gold cases**: frozen
input-to-expected-output pairs that let you check the pipeline hasn't regressed after
prompt edits.

## How a gold case will work (planned)

```
evals/
  cases/<case-name>/
    inputs/            frozen copy of an advisor's inputs/ directory
    expected/
      profile_card.json    hand-verified "gold" profile card
      fit_notes.md         key connection points that MUST appear (and fabrications that must NOT)
```

## How to add one (planned)

1. Run the pipeline on an advisor and hand-verify every artifact.
2. Copy the `inputs/<slug>/` directory into `evals/cases/<case-name>/inputs/`.
3. Save the verified artifacts under `expected/`.
4. Re-run the pipeline on the frozen inputs after any prompt change and diff against
   `expected/` — grounding regressions (dropped citations, invented fields) are the main
   thing to catch.

Only use fictional or fully-public advisor materials in committed gold cases — this
directory is tracked by git.
