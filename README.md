<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/banner-dark.svg"><img alt="PhD Outreach Agent: research one possible PhD advisor from your own files, then get a cold email and an interview-prep pack where every claim points to a source." src="docs/readme/banner-light.svg" width="100%"></picture>

<p align="center">
  <img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-3257d6">
  <img alt="Runs in Claude Code" src="https://img.shields.io/badge/runs%20in-Claude%20Code-3257d6">
  <img alt="No API key" src="https://img.shields.io/badge/API%20key-not%20needed-1a7f45">
</p>

## 1 · What it is

**For people writing to a possible PhD supervisor: it reads what you collected about one advisor and about yourself, and drafts a cold email and an interview-prep pack in which every sentence can be traced back to a source.**

Before: you skim a professor's homepage, write a hopeful email, and risk getting a paper title or a grant wrong. After: a pipeline of seven small steps turns your files into a grounded advisor card, an honest two-sided fit report, three tone variants of a short email with a **claims ledger** (each sentence → its source), a 16-item check, and an interview pack. It stops twice so you can review. It never sends anything: **the agent drafts, you send.**

<img alt="The local web cockpit: inputs on the left, and on the right the verified cold email to a fictional professor with its claims ledger" src="docs/readme/shot-main.png" width="100%">

<sub>The real cockpit (`server.py` + `web/index.html`), showing demo data: the fictional advisor shipped in [`inputs/example-advisor/`](inputs/example-advisor/) and a made-up applicant. Full demo email: [`docs/demo/example-advisor-draft_v2.md`](docs/demo/example-advisor-draft_v2.md).</sub>

## 2 · Architecture

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/architecture-dark.svg"><img alt="Architecture: inputs/applicant and inputs/slug are read by the slash-command pipeline (/profile-me, /intake and /extract, /fit /draft /verify, /interview-prep), which writes drafts/draft_v2.md and interview_prep.md." src="docs/readme/architecture-light.svg" width="100%"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/flow-dark.svg"><img alt="One advisor: profile me, intake and extract (stop to review), fit (stop to verify), draft and verify, send it yourself." src="docs/readme/flow-light.svg" width="100%"></picture>

## 3 · Screenshots

<img alt="The cockpit's pipeline: seven steps from Profile me to Interview prep, each with Run and View buttons, and two amber review reminders between the steps" src="docs/readme/shot-a.png" width="100%">

<sub>The seven steps, each with **Run** and **View**. The two amber bars are the mandatory review stops.</sub>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/stats-dark.svg"><img alt="7 stages, 2 review stops, 16 checklist items with 4 hard-fail, 0 API keys or Python packages. Lines per stage: profile-me 44, intake 82, extract 63, fit 54, draft 56, verify 46, interview-prep 41." src="docs/readme/stats-light.svg" width="100%"></picture>

## 4 · Install

You need a Claude **Pro or Max** plan and Claude Code. Make sure no API key is set, so runs use your subscription:

```bash
git clone https://github.com/GabrielPower1969/research-phd-outreach.git
cd research-phd-outreach
echo $ANTHROPIC_API_KEY        # should print nothing; if it does: unset ANTHROPIC_API_KEY
```

**Way A: slash commands in Claude Code.** Run `claude` in the folder, then try the fictional example first:

```
/profile-me                       # once: your materials → memory/applicant_profile.md
/intake example-advisor           # clean sources + fetch public URLs → S1, S2, …
/extract example-advisor          # grounded profile card      → STOP: you review it
/fit example-advisor              # honest fit report          → STOP: you review it
/draft example-advisor            # three tone variants + claims ledger   (deliverable 1)
/verify example-advisor           # 16-item checklist; draft_v2 if anything fails
/interview-prep example-advisor   # interview pack                          (deliverable 2)
```

**Way B: the local web cockpit.** Python standard library only, nothing to install:

```bash
python3 server.py                 # open http://127.0.0.1:8765
```

<img alt="Terminal: server.py prints its banner with the address, the claude CLI it found and its headless flags; the status API lists which artifacts exist for example-advisor" src="docs/readme/terminal.svg" width="100%">

<sub>Port 8799 here because 8765 was busy. Every artifact shows `true` because the demo files were placed in `memory/` for the screenshots.</sub>

Drag your files into **About you** and the advisor's into **This advisor**, add public links, and click **Add to inputs**. Then work down the **Pipeline**. Each **Run** calls the `claude` CLI on your subscription; if it cannot find the CLI, it shows the exact command to paste into Claude Code instead.

| You need | Version | Why |
|---|---|---|
| Claude Code | any recent | Runs the seven stages in [`.claude/commands/`](.claude/commands/) |
| Claude Pro or Max | – | The runs use your plan, not metered API tokens |
| Python | 3.8+ | Only for the optional cockpit. Standard library only |

| Cockpit setting | What it does |
|---|---|
| `ALLOW_ALL=1 python3 server.py` | Lets headless runs fetch URLs and write files without asking each time (adds `--dangerously-skip-permissions`, on your own machine). Leave it off to be asked per tool |
| `CLAUDE_BIN=/path/to/claude` | Points at a specific CLI |
| `PORT=9000` | Changes the port. The server only listens on `127.0.0.1` |

**Then send it yourself:** read the final draft, check any research question against the paper it cites, attach your CV, and send from your own mail.

## 5 · The architecture in plain words

Think of it as **a careful research assistant with a notebook.** You hand them a pile of papers. They number every page (S1, S2 …), write a fact card about the professor with a page number next to each fact, compare it with your CV, and draft a short letter. Next to the letter they keep a list saying which page each sentence came from. Twice they stop and say: “check this before I go on.”

| Part | In plain words | Where in the code |
|---|---|---|
| The house rules | Evidence over fluency, never invent, two review stops, everything on disk | [`CLAUDE.md`](CLAUDE.md) |
| About you | Turns your CV and exports into a profile where every fact is cited (A1, A2 …) | [`.claude/commands/profile-me.md`](.claude/commands/profile-me.md) |
| The page numberer | Cleans each advisor source and gives it an ID; public URLs are fetched, login-walled ones are logged as unreachable, never made up | [`.claude/commands/intake.md`](.claude/commands/intake.md) |
| The fact card | A JSON card of the advisor in which every field cites a source | [`.claude/commands/extract.md`](.claude/commands/extract.md) |
| The honest match | A fit counts only with evidence on both sides; research questions are marked “needs verification” | [`.claude/commands/fit.md`](.claude/commands/fit.md) |
| The letter + ledger | Three tones of the same ≤150-word email, plus the claims ledger | [`.claude/commands/draft.md`](.claude/commands/draft.md), [`templates/email.md`](templates/email.md) |
| The inspector | Runs 16 checks; any hard fail (unbacked sentence, invented paper, wrong author, unverified question) forces a fixed `draft_v2` | [`.claude/commands/verify.md`](.claude/commands/verify.md), [`rubrics/email_checklist.md`](rubrics/email_checklist.md) |
| The interview pack | Self-intro, a CV re-ordered for this advisor (nothing added), why this advisor, why this direction, likely Q&A | [`.claude/commands/interview-prep.md`](.claude/commands/interview-prep.md), [`templates/interview_prep.md`](templates/interview_prep.md) |
| The cockpit | A small local web page that presses the same buttons and shows the results | [`server.py`](server.py), [`web/index.html`](web/index.html) |

**Follow one run:** you drop the professor's homepage into `inputs/jane-doe/`. `/intake` saves it as `S1.md`. `/extract` writes `profile_card.json` with “S1” next to each field, and stops. You check it. `/fit` compares the card with your profile and stops again; you mark one research question as verified. `/draft` writes three tones and the ledger, `/verify` checks all 16 items and writes `draft_v2.md`. You read it and send it yourself.

**Why it is built this way:** each step reads and writes plain files, so you can open, edit or reject anything in your normal editor. It runs inside Claude Code because the review stops need a person in the loop, and because it uses your subscription instead of an API key.

<details><summary><b>Folder layout and privacy</b></summary>

```
server.py            the local cockpit server (standard library, no API key)
web/index.html       the cockpit page (drag-drop, run, viewer)
.claude/commands/    the seven stages as slash commands
memory/
  applicant_profile.template.md   tracked scaffold (copy → applicant_profile.md)
  applicant_profile.md            your real profile (git-ignored)
  applicant_sources/              cited A1.md, A2.md, … (git-ignored)
  lessons.md                      status log across advisors
  advisors/<slug>/                per-advisor files (git-ignored, stays local)
    sources/           cleaned sources S1.md, S2.md, … + index.md
    profile_card.json  grounded advisor profile, every field cited
    fit_report.md      two-sided fit + candidate questions
    drafts/            email drafts with claims ledgers   (deliverable 1)
    interview_prep.md  interview pack                      (deliverable 2)
inputs/
  applicant/           your own materials (git-ignored except README)
  <slug>/              advisor materials, incl. urls.txt (git-ignored except the example)
  example-advisor/     the shipped fictional example (tracked)
templates/             email.md, interview_prep.md
rubrics/email_checklist.md   the verification rubric (hard-fail rules)
evals/                 roadmap stub for gold-case evaluation
docs/                  README images and the demo email
```

**Privacy:** your profile, its sources, every per-advisor file, your raw inputs, `.env` and `*.key` are all git-ignored. Only scaffolding, templates and the clearly fictional example advisor are tracked, so forking or pushing this repo does not publish your research, drafts or CV. The cockpit listens on `127.0.0.1` only and holds no AI and no secrets.

</details>

---

<details><summary><b>中文速览</b></summary>

**一句话：** 给它你自己的材料和一位潜在博导的材料，它一步步生成一封冷启动邮件和一份面试准备包，每句话都能追到出处；它只起草，邮件由你自己发。

**怎么装：** 需要 Claude Pro / Max 和 Claude Code，确认没有设置 `ANTHROPIC_API_KEY`。在仓库里运行 `claude`，按顺序执行 `/profile-me`、`/intake`、`/extract`、`/fit`、`/draft`、`/verify`、`/interview-prep`；或者 `python3 server.py` 打开本地网页驾驶舱，拖文件、点 Run。

**架构一句话：** 像一位带笔记本的研究助理：每份材料编号（S1、S2…），导师信息卡每条都标出处，匹配必须两边都有证据，邮件旁边附一张「每句话来自哪里」的对照表，16 项检查不过就改出 v2；在 `/extract` 和 `/fit` 之后各停一次等你确认。所有文件都在本地，个人资料不进 git。

</details>

<sub>MIT · © 2026 · Christchurch, New Zealand</sub>
