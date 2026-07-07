---
description: Applicant intake — ingest your own materials into a cited applicant profile
argument-hint: (no argument)
---

# /profile-me

Build/refresh the **applicant** profile from the user's own materials. Run this once (and
again whenever you add materials); the result is reused across all advisors. Follow
CLAUDE.md's golden rules — cite every source, never fabricate.

## Contract

- **Read** everything in `inputs/applicant/` (CV/résumé, LinkedIn export, GitHub pages,
  project write-ups, patents, video transcripts/captions, etc.), plus any public URLs in
  `inputs/applicant/urls.txt`.
- **Write**:
  - `memory/applicant_sources/A1.md`, `A2.md`, … — one clean, cited source per input,
    with front-matter (`id`, `type`, `title`, `path` or `url`).
  - `memory/applicant_profile.md` — the human-readable profile, each factual line tracing
    to an A-source. Keep the section structure from `memory/applicant_profile.template.md`.

## Auto-fetch (public pages only)

For each URL in `inputs/applicant/urls.txt`, try to fetch the **public** page text (prefer
`WebFetch`; use the Chrome browser tools only if already available). Save fetched text as
an `A*.md` source with the URL recorded. If a fetch fails or the page needs a login
(LinkedIn, TikTok, 小红书), do **not** guess its contents — log it as `unreachable` and ask
the user to paste that page's text into `inputs/applicant/` as a file.

## Rules

- Multi-modal is fine (video transcripts, image-derived text) but the text must come from
  a real file or a successful fetch — never invented.
- Mark anything uncertain as `TODO` in the profile; TODOs must never be used as factual
  claims downstream.
- Prefer specifics (numbers, dates, named systems) — they become the applicant-side
  evidence that `/fit` and `/interview-prep` quote.

## Finish

Summarize what was ingested (list A-sources), list unreachable URLs and any `TODO`s the
user should resolve, and update `memory/lessons.md`. This command has no mandatory
checkpoint, but tell the user to skim `applicant_profile.md` before running `/fit`.
