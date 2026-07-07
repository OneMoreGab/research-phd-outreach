---
description: Stage 4 — draft the outreach email in three tone variants with a claims ledger
argument-hint: <advisor-slug>
---

# /draft $ARGUMENTS

You are running **Stage 4 (draft)** of the phd-outreach-agent pipeline for advisor slug
`$ARGUMENTS`. Follow CLAUDE.md's golden rules. You draft; the user sends. **Never send
email or suggest you could.**

## Contract

- **Read only**:
  - `memory/advisors/$ARGUMENTS/fit_report.md` (stop if missing — user must run and
    review `/fit $ARGUMENTS` first),
  - `memory/applicant_profile.md`,
  - `templates/email.md`,
  - `rubrics/email_checklist.md`.
- **Write only** `memory/advisors/$ARGUMENTS/drafts/draft_v1.md`.

## Drafting rules

- Produce **THREE tone variants** — `professional`, `balanced`, `warm` — that share the
  **same facts and the same verified connection points**. Only tone, phrasing, and warmth
  differ between variants; never the substance.
- Each variant follows `templates/email.md` exactly:
  - subject line per the template,
  - body **≤ ~150 words**,
  - three connected short paragraphs (who + why now → specific paper + connection +
    question → what I bring + one ask + CV attached),
  - address the advisor by **last name** (first contact).
- **At most one research question**, and only if the user has marked it verified in
  `fit_report.md`. If none is verified, omit the question and insert a bracketed note:
  `[No research question included — none verified yet; verify one in fit_report.md and re-draft.]`
- Mention an aligned grant/project only if the fit report carries one (with its source).
- No generic praise ("your impressive work"). Every specific sentence must trace to
  evidence.
- Use `[TODO: …]` placeholders for anything still unresolved in the applicant profile
  (name, term, etc.) — never invent them.

## Claims ledger

Append to `draft_v1.md` a **Claims ledger** section: a table mapping **every factual
sentence** in the shared draft content to its evidence — either a source ID (advisor-side)
or a quoted line from `memory/applicant_profile.md` (applicant-side).

`| # | Sentence (or fragment) | Side | Evidence |`

If a sentence cannot be mapped, **remove it from all three variants** before finishing —
do not keep it and footnote it.

## Finish

Tell the user to pick a variant, then run `/verify $ARGUMENTS`. Update
`memory/lessons.md`. Do not send anything.
