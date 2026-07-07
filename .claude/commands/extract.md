---
description: Stage 2 — build a grounded advisor profile card from the cleaned sources
argument-hint: <advisor-slug>
---

# /extract $ARGUMENTS

You are running **Stage 2 (extract)** of the phd-outreach-agent pipeline for advisor slug
`$ARGUMENTS`. Follow CLAUDE.md's golden rules — especially: never fabricate, and cite a
source ID for every field.

## Contract

- **Read only** `memory/advisors/$ARGUMENTS/sources/` (the S*.md files and index.md).
  If it doesn't exist, stop and tell the user to run `/intake $ARGUMENTS` first.
- **Write only** `memory/advisors/$ARGUMENTS/profile_card.json`.

## Grounding rules

- Every field cites the source ID(s) it came from.
- If a field cannot be grounded in a source, it is an **empty array / null — never a
  guess**. Do not infer grants from vibes, do not "complete" paper titles, do not
  estimate years.
- Prefer **recent** work and work where the advisor is **first or last author** when
  choosing representative papers.
- `open_questions` must be questions the advisor **signalled** (in a future-work section,
  homepage statement, talk abstract, etc.) — not questions you invented.

## profile_card.json shape

```json
{
  "slug": "$ARGUMENTS",
  "name":        { "value": "...", "sources": ["S1"] },
  "affiliation": { "value": "...", "sources": ["S1"] },
  "research_themes": [ { "theme": "...", "sources": ["S1", "S3"] } ],
  "methods":         [ { "method": "...", "sources": ["S2"] } ],
  "recent_trajectory": { "value": "1-3 sentences on where the work is heading", "sources": ["S2", "S3"] },
  "representative_papers": [
    {
      "title": "...",
      "year": 2025,
      "author_role": "first|last|middle|unknown",
      "is_supervised": true,
      "one_line": "what the paper does, in one line grounded in the source",
      "source": "S2"
    }
  ],
  "open_questions":      [ { "question": "as signalled by the advisor", "sources": ["S3"] } ],
  "lab_student_signals": [ { "signal": "e.g. 'recruiting PhD students for 2027'", "sources": ["S1"] } ],
  "grants":              [ { "name": "...", "detail": "...", "sources": ["S4"] } ]
}
```

(`is_supervised` = the paper appears to be advisor-supervised student work, e.g. advisor
is last author with student first authors.)

## Mandatory checkpoint

After writing the file, print a short human-readable summary of the card, list any fields
you left empty for lack of evidence, and then **STOP**. Ask the user to review
`profile_card.json` (and correct or add sources if needed) before running
`/fit $ARGUMENTS`. Do not proceed to fit yourself. Update `memory/lessons.md`.
