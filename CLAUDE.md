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
inputs/applicant/  →  /profile-me  ─┐
                                    ├─→  /fit  →  [USER REVIEW]  →  /draft  →  /verify   (deliverable 1: cold email)
inputs/<slug>/  →  /intake  →  /extract  →  [USER REVIEW]  ─┘                └─→  /interview-prep  (deliverable 2)
```

- `/profile-me` builds the **applicant** side once; it's reused for every advisor.
- `/intake … /verify` and `/interview-prep` run **per advisor** and take the slug as
  their argument, e.g. `/intake example-advisor`.

## Two deliverables

1. **Cold-outreach email** — `memory/advisors/<slug>/drafts/draft_v{1,2}.md` (three tone
   variants + claims ledger).
2. **Interview-prep dossier** — `memory/advisors/<slug>/interview_prep.md` (self-intro,
   advisor-tailored CV, why-this-advisor, why-this-direction, proposal ideas, an H1/H2
   knowledge-gap outline, likely Q&A, evidence ledger).

## Input sources

Sources may describe the **applicant** (`inputs/applicant/`) or the **advisor**
(`inputs/<slug>/`): CV/résumé, LinkedIn, GitHub, project write-ups, papers, homepages,
news, and video transcripts (YouTube / TikTok / 小红书). Two adapters ingest them:

- **Local files** — anything dropped into the input folder.
- **Public-page auto-fetch** — URLs listed in `urls.txt` are fetched (public pages only)
  and turned into cited sources. Login-walled pages (LinkedIn, TikTok, 小红书) are **not**
  scraped; the user pastes their text as a file instead. A failed/blocked fetch is logged
  as `unreachable`, never invented.

## Stage contracts

| Stage           | Reads                                                                 | Writes                                              |
|-----------------|-----------------------------------------------------------------------|-----------------------------------------------------|
| /profile-me     | `inputs/applicant/*`, `inputs/applicant/urls.txt`                     | `memory/applicant_sources/A*.md`, `memory/applicant_profile.md` |
| /intake         | `inputs/<slug>/*`, `inputs/<slug>/urls.txt`                          | `memory/advisors/<slug>/sources/S*.md`, `sources/index.md` |
| /extract        | `memory/advisors/<slug>/sources/`                                     | `memory/advisors/<slug>/profile_card.json`          |
| /fit            | `profile_card.json`, `memory/applicant_profile.md`                    | `memory/advisors/<slug>/fit_report.md`              |
| /draft          | `fit_report.md`, `applicant_profile.md`, `templates/email.md`, `rubrics/email_checklist.md` | `memory/advisors/<slug>/drafts/draft_v1.md` |
| /verify         | chosen draft + its claims ledger, `rubrics/email_checklist.md`        | verification table; `drafts/draft_v2.md` if needed  |
| /interview-prep | `fit_report.md`, `profile_card.json`, `applicant_profile.md`, `templates/interview_prep.md` | `memory/advisors/<slug>/interview_prep.md` |

## Local cockpit (optional)

`server.py` + `web/index.html` are a dependency-free local web app (Python stdlib, **no
API key**). Drag in materials, then each "Run" button shells out to the `claude` CLI in
headless mode — which runs on the Pro/Max subscription. If the CLI isn't found, every run
degrades to showing the exact slash command to paste into an interactive session. The
cockpit is a convenience layer only; the slash commands remain the source of truth and
work identically when typed by hand.

## Working conventions

- The advisor slug is a lowercase-kebab-case directory name; the same slug is used under
  `inputs/` and `memory/advisors/`.
- Source IDs (S1, S2, …) are assigned once by `/intake` and are stable for the life of
  the advisor directory. Later stages must reference sources only by these IDs.
- Prefer recent work where the advisor is first or last author when assessing what a lab
  actually does.
- After finishing any stage, append/update a row in `memory/lessons.md` (advisor slug,
  stage completed, date, notes).
- Privacy: `memory/advisors/*`, `memory/applicant_profile.md`, `memory/applicant_sources/`,
  and real input folders are gitignored — outreach research and personal data stay local.
  Only scaffolding, templates (e.g. `applicant_profile.template.md`), and the fictional
  `inputs/example-advisor/` are tracked. When filling the applicant profile, write the real
  data to `memory/applicant_profile.md` (gitignored), not to the tracked template.
