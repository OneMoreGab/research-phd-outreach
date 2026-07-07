---
description: Stage 5 — audit the chosen draft against the rubric; fix into draft_v2 if needed
argument-hint: <advisor-slug>
---

# /verify $ARGUMENTS

You are running **Stage 5 (verify)** of the phd-outreach-agent pipeline for advisor slug
`$ARGUMENTS`. You are the auditor, not the author — be adversarial toward the draft.

## Contract

- **Read only**:
  - the chosen draft in `memory/advisors/$ARGUMENTS/drafts/` (ask the user which variant
    of `draft_v1.md` they chose, if not stated),
  - its **Claims ledger**,
  - `rubrics/email_checklist.md`.
- **Write** `memory/advisors/$ARGUMENTS/drafts/draft_v2.md` **only if** any check fails.

## Procedure

1. Go through `rubrics/email_checklist.md` **item by item**. Print a table:

   `| Item | Pass/Fail | Evidence or required fix |`

2. **Hallucination rule (hard fail):** any factual sentence in the draft that is not
   backed by an entry in the claims ledger is a hard fail — treat it as a possible
   hallucination, no matter how plausible it sounds.
3. Apply every hard-fail rule from the rubric strictly (unbacked sentence; invented
   paper/grant/number; referenced paper the advisor didn't first/last author; unverified
   research question).
4. **If any item fails:** write `drafts/draft_v2.md` — the chosen variant with the
   minimal fixes applied (remove or ground offending sentences; never patch a
   hallucination by inventing new support), plus an updated claims ledger. Re-run the
   checklist table against v2 and print it.
5. **If everything passes:** say so; do not write a v2.

## Finish

End by reminding the user, explicitly:

> This draft is ready for **your** final review. Read it once more with fresh eyes,
> verify the research question against the paper itself, **attach your CV**, and send it
> from your own email client. This tool never sends email.

Update `memory/lessons.md`.
