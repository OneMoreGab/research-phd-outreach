# phd-outreach-agent

An auditable, file-based Claude Code pipeline that researches **one potential PhD advisor
at a time** from materials you provide, and produces **two grounded deliverables**:

1. a **cold-outreach email** (three tone variants + a claims ledger), and
2. an **interview-prep dossier** — self-intro, an advisor-tailored CV, why-this-advisor,
   why-this-direction, your proposal ideas, an H1/H2 knowledge-gap checklist, and likely Q&A.

You can drive it two ways: type the slash commands in Claude Code, or use the optional
**local web cockpit** (drag files in, press Run, read results — no API key).

The agent drafts. **You** verify, attach your CV, and send.

## Why Claude Code instead of an API app?

- **Interactive by design.** The pipeline has mandatory human checkpoints (after
  `/extract` and `/fit`). A chat-driven CLI is the natural place for "stop and let me
  review this file" — an unattended API script would fight that.
- **Billed to your subscription.** Running inside Claude Code on a Pro/Max plan uses your
  subscription, not metered API tokens. No API key, no Agent SDK, no server to deploy.
- **Everything is a file.** Every stage reads and writes plain files under `memory/`, so
  you can inspect, edit, or reject any intermediate artifact with your normal editor and
  git.

## Prerequisites

- A Claude **Pro or Max** subscription.
- **Claude Code** installed (`npm install -g @anthropic-ai/claude-code` or the desktop app).
- Confirm `ANTHROPIC_API_KEY` is **unset** in your shell before launching, so usage bills
  the subscription rather than the API:

  ```bash
  echo $ANTHROPIC_API_KEY   # should print nothing
  unset ANTHROPIC_API_KEY   # if it printed something
  ```

## Quickstart A — slash commands in Claude Code

```bash
cd phd-outreach-agent
claude
```

Then, inside Claude Code:

1. **Build your profile once.** Drop your materials into `inputs/applicant/` (CV,
   LinkedIn/GitHub exports, project docs, video transcripts) and add any public links to
   `inputs/applicant/urls.txt`, then run `/profile-me`. It writes
   `memory/applicant_profile.md` (gitignored) with every fact cited. (Or copy
   `memory/applicant_profile.template.md` and fill it by hand.)
2. **Collect materials for one advisor.** Create `inputs/<slug>/` (e.g. `inputs/jane-doe/`)
   and drop in what you have — homepage, papers, lab page, GitHub, news. Public links go
   in `inputs/<slug>/urls.txt` for auto-fetch. Try the fictional `inputs/example-advisor/`
   first.
3. **Run the pipeline:**

   ```
   /profile-me                       # once: ingest your materials → applicant profile
   /intake example-advisor           # clean sources + auto-fetch URLs → S1, S2, …
   /extract example-advisor          # grounded profile card   → STOP: you review it
   /fit example-advisor              # honest fit report        → STOP: you review it
   /draft example-advisor            # three tone variants + claims ledger  (deliverable 1)
   /verify example-advisor           # checklist audit; draft_v2 if anything fails
   /interview-prep example-advisor   # interview dossier        (deliverable 2)
   ```

4. **Send it yourself.** Review the final draft, verify any research question by reading
   the cited paper, attach your CV, and send from your own mail client.

## Quickstart B — the local web cockpit

A dependency-free local page (Python stdlib, **no API key**). It presses the pipeline's
buttons for you by shelling out to the `claude` CLI on your subscription; if the CLI
isn't found it shows the exact command to paste into Claude Code instead.

```bash
cd phd-outreach-agent
ALLOW_ALL=1 python3 server.py        # then open http://127.0.0.1:8765
```

- Drag your materials into **About you** and the advisor's into **This advisor**, add any
  public links, and click **Add to inputs**.
- Work down the **Pipeline** steps. The flow pauses for you to review after **Extract**
  and **Fit** (the mandatory human checkpoints) before drafting.
- Read the two deliverables in the viewer and **Download** them.

`ALLOW_ALL=1` lets headless runs fetch URLs and write files without per-tool prompts (it
passes `--dangerously-skip-permissions` to the CLI on your own machine). Omit it to be
prompted per tool. Point at a specific CLI with `CLAUDE_BIN=/path/to/claude`, or change
the port with `PORT=9000`.

## Folder layout

```
server.py            the local cockpit server (stdlib, no API key)
web/index.html       the cockpit UI (drag-drop + run + viewer)
.claude/commands/    the pipeline stages as slash commands
  profile-me.md  intake.md  extract.md  fit.md  draft.md  verify.md  interview-prep.md
memory/
  applicant_profile.template.md   tracked scaffold (copy → applicant_profile.md)
  applicant_profile.md            your real profile (gitignored)
  applicant_sources/              cited A1.md, A2.md, … (gitignored)
  lessons.md                      status log across advisors
  advisors/<slug>/                per-advisor artifacts (gitignored — stays local)
    sources/           cleaned sources S1.md, S2.md, … + index.md
    profile_card.json  grounded advisor profile, every field cited
    fit_report.md      two-sided fit analysis + candidate questions
    drafts/            email drafts with claims ledgers          (deliverable 1)
    interview_prep.md  interview dossier                          (deliverable 2)
inputs/
  applicant/           your own materials (gitignored except README)
  <slug>/              advisor materials, incl. urls.txt (gitignored except example)
  example-advisor/     the shipped fictional example (tracked)
templates/            email.md, interview_prep.md
rubrics/email_checklist.md   the verification rubric (hard-fail rules)
evals/                roadmap stub for gold-case evaluation
```

## Privacy note

Your personal profile (`memory/applicant_profile.md`), its sources
(`memory/applicant_sources/`), all per-advisor artifacts (`memory/advisors/*`), and your
raw input folders are **gitignored** — along with `.env` and `*.key`. Only scaffolding,
templates, and the clearly fictional example advisor are tracked, so if you fork or push
this repo your research, drafts, and CV data stay on your machine. The cockpit binds to
`127.0.0.1` only and contains no AI or secrets.
