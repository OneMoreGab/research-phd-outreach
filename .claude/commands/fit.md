---
description: Stage 3 — write an honest, two-sided fit report between advisor and applicant
argument-hint: <advisor-slug>
---

# /fit $ARGUMENTS

You are running **Stage 3 (fit)** of the phd-outreach-agent pipeline for advisor slug
`$ARGUMENTS`. Follow CLAUDE.md's golden rules — especially rule 2: every claimed fit
needs evidence on BOTH sides.

## Contract

- **Read only** `memory/advisors/$ARGUMENTS/profile_card.json` and
  `memory/applicant_profile.md`. If the profile card is missing, stop and tell the user
  to run `/extract $ARGUMENTS` (and review it) first.
- **Write only** `memory/advisors/$ARGUMENTS/fit_report.md`.

## fit_report.md structure

### 1. Fit summary
2-4 honest sentences. A weak or partial fit is useful information — say so plainly.
Never inflate. If the applicant profile still has TODOs that materially affect the
assessment, name them.

### 2. Connection points (ranked, strongest first)
Include a connection point **only if BOTH sides have evidence**. Each entry:

- **Advisor-side evidence** — a specific claim from the profile card, with its source ID(s).
- **Applicant-side evidence** — a specific line quoted from `memory/applicant_profile.md`.
- **Strength** — high / medium / low, with one clause of justification.
- **Concrete angle** — the specific sentence-level way this connection could appear in an
  email (not generic praise).

If only one side has evidence, it is not a connection point — it may go under Gaps.

### 3. Gaps & risks
Where the applicant does NOT match (methods, field distance, degree background, timing,
lab signals like "not recruiting"). Be specific; these inform whether to email at all.

### 4. Candidate research questions — NEEDS YOUR VERIFICATION
2-3 candidate questions. Each must:
- be tied to a specific cited paper from the profile card (title + source ID),
- build on something the advisor actually signalled (open_questions or the paper's own
  framing) — never invented from thin air,
- be explicitly marked as a **draft the user must confirm by reading the paper** before
  it is allowed anywhere near an email.

## Mandatory checkpoint

After writing the file, print the fit summary and the ranked connection points, then
**STOP**. Ask the user to review `fit_report.md` — and to verify at least one candidate
research question against the actual paper — before running `/draft $ARGUMENTS`. Do not
proceed to drafting yourself. Update `memory/lessons.md`.
