# phd-outreach-agent

A small, auditable, file-based pipeline that researches ONE potential PhD advisor from
materials the user provides, and drafts a grounded cold-outreach email. It runs
interactively inside Claude Code on a Pro/Max subscription. It is NOT an API app, uses no
Agent SDK, and requires no API key. Every step writes an inspectable file. The agent
drafts; the user sends.

## Golden rules

1. **Decoupled stages.** Each stage is a slash command that reads/writes files through a
   fixed contract (see "Stage contracts" below). No stage reaches into another stage's
   internals — a stage may only consume the files the previous stage committed to disk.
2. **Evidence over fluency.** Every specific claim about an advisor cites a source ID
   (S1, S2, …). Every claimed "fit" has evidence on BOTH sides: advisor-side (a cited
   source) AND applicant-side (a line from `memory/applicant_profile.md`).
3. **Never fabricate.** No invented papers, quotes, grants, titles, numbers, or research
   questions. If a claim can't be grounded in a source on disk, drop it. An empty field
   is always better than a guessed one.
4. **Research questions are candidates only.** Every proposed research question is flagged
   "NEEDS VERIFICATION". The user finalizes them by reading the actual papers.
5. **Mandatory human checkpoints.** Stop and wait for the user's explicit review after
   `/extract` and after `/fit`. The agent NEVER sends email — it only writes drafts.
6. **Everything on disk.** All per-advisor artifacts live under
   `memory/advisors/<slug>/`. No hidden state.

## Pipeline

```
inputs/<slug>/  →  /intake  →  /extract  →  [USER REVIEW]  →  /fit  →  [USER REVIEW]  →  /draft  →  /verify
```

Each command takes the advisor slug as its argument, e.g. `/intake example-advisor`.

## Stage contracts

| Stage    | Reads                                                                 | Writes                                              |
|----------|-----------------------------------------------------------------------|-----------------------------------------------------|
| /intake  | `inputs/<slug>/*`                                                     | `memory/advisors/<slug>/sources/S*.md`, `sources/index.md` |
| /extract | `memory/advisors/<slug>/sources/`                                     | `memory/advisors/<slug>/profile_card.json`          |
| /fit     | `profile_card.json`, `memory/applicant_profile.md`                    | `memory/advisors/<slug>/fit_report.md`              |
| /draft   | `fit_report.md`, `applicant_profile.md`, `templates/email.md`, `rubrics/email_checklist.md` | `memory/advisors/<slug>/drafts/draft_v1.md` |
| /verify  | chosen draft + its claims ledger, `rubrics/email_checklist.md`        | verification table; `drafts/draft_v2.md` if needed  |

## Working conventions

- The advisor slug is a lowercase-kebab-case directory name; the same slug is used under
  `inputs/` and `memory/advisors/`.
- Source IDs (S1, S2, …) are assigned once by `/intake` and are stable for the life of
  the advisor directory. Later stages must reference sources only by these IDs.
- Prefer recent work where the advisor is first or last author when assessing what a lab
  actually does.
- After finishing any stage, append/update a row in `memory/lessons.md` (advisor slug,
  stage completed, date, notes).
- `memory/advisors/*` is gitignored: real outreach research stays local. Only the
  scaffolding and the fictional example under `inputs/example-advisor/` are tracked.
