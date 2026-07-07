---
description: Stage 6 — generate the detailed interview-prep dossier (2nd deliverable)
argument-hint: <advisor-slug>
---

# /interview-prep $ARGUMENTS

Generate the second deliverable: a detailed interview-prep dossier for advisor slug
`$ARGUMENTS`. Run this after `/fit` has been reviewed (it reuses the verified connection
points). Follow CLAUDE.md's golden rules.

## Contract

- **Read only**:
  - `memory/advisors/$ARGUMENTS/fit_report.md` (stop if missing — run/review `/fit` first),
  - `memory/advisors/$ARGUMENTS/profile_card.json`,
  - `memory/applicant_profile.md`,
  - `templates/interview_prep.md`.
- **Write only** `memory/advisors/$ARGUMENTS/interview_prep.md`.

## Rules

- Produce every section listed in `templates/interview_prep.md`, in order:
  self-introduction; advisor-tailored CV; why this advisor; why this direction; proposal
  ideas (NEEDS VERIFICATION); knowledge-to-fill-in as an H1/H2 outline; likely
  questions & answers; and the evidence-ledger appendix.
- **Tailored CV = selection and emphasis only.** Every bullet must already exist in
  `applicant_profile.md`. Do not invent experience, skills, titles, numbers, or dates.
  Mark honest gaps as `[TODO: add if true]`.
- **Proposal ideas are candidates**, each tied to a cited paper/theme and explicitly
  flagged as a draft to confirm by reading the papers.
- The knowledge outline uses real `#` (H1) topics and `##` (H2) subtopics; mark any topic
  not directly evidenced in a source as `(inferred — verify)`.
- Two-sided evidence for every "why this advisor" point (source ID + profile line).
- End with the evidence ledger; remove anything you cannot map.

## Finish

Tell the user this is a **prep aid, not a script** — they must verify the proposal ideas
against the real papers and confirm any `TODO`s before an interview. Update
`memory/lessons.md`. This command never contacts anyone.
