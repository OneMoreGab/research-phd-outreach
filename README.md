# phd-outreach-agent

An auditable, file-based Claude Code pipeline that researches **one potential PhD advisor
at a time** from materials you provide, and drafts a grounded cold-outreach email.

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

## Quickstart

```bash
cd phd-outreach-agent
claude
```

Then, inside Claude Code:

1. **Fill in your profile.** Edit `memory/applicant_profile.md` — resolve the `TODO`
   markers (names, years, projects). The fit stage is only as good as this file.
2. **Collect materials for one advisor.** Create `inputs/<slug>/` (e.g.
   `inputs/jane-doe/`) and drop in whatever you have: saved homepage HTML/text, paper
   abstracts, a lab page, a CV, news posts. Try the shipped fictional example first:
   `inputs/example-advisor/`.
3. **Run the pipeline:**

   ```
   /intake example-advisor     # clean sources, assign stable IDs S1, S2, …
   /extract example-advisor    # grounded profile card  → STOP: you review it
   /fit example-advisor        # honest fit report      → STOP: you review it
   /draft example-advisor      # three tone variants + claims ledger
   /verify example-advisor     # checklist audit; draft_v2 if anything fails
   ```

4. **Send it yourself.** Review the final draft, verify any research question by reading
   the cited paper, attach your CV, and send from your own mail client.

## Folder layout

```
.claude/commands/    the five pipeline stages (slash commands)
memory/
  applicant_profile.md   your background (edit me first)
  lessons.md             status log across advisors
  advisors/<slug>/       per-advisor artifacts (gitignored — stays local)
    sources/             cleaned sources S1.md, S2.md, … + index.md
    profile_card.json    grounded advisor profile, every field cited
    fit_report.md        two-sided fit analysis + candidate questions
    drafts/              email drafts with claims ledgers
inputs/<slug>/       raw materials you collect per advisor
templates/email.md   the email structure and domain rules
rubrics/email_checklist.md   the verification rubric (hard-fail rules)
evals/               roadmap stub for gold-case evaluation
```

## Privacy note

`memory/advisors/*` is **gitignored** (along with `.env` and `*.key`). Your real advisor
research and drafts never leave this machine via git — only the scaffolding and the
clearly fictional example advisor are tracked. If you fork this repo publicly, your
outreach stays local.
