# inputs/applicant/ — your own materials (global, reused across advisors)

Drop anything that describes **you** here, then run `/profile-me`. It ingests these into
cited applicant sources (A1, A2, …) and rewrites `memory/applicant_profile.md`.

This folder is **gitignored** (except this README) — your personal data stays local.

## What to drop

- Your CV / résumé (PDF, DOCX, or text).
- A saved copy of your LinkedIn page, or an exported PDF ("More → Save to PDF").
- Your GitHub profile or key repo READMEs (save the page or paste the text).
- Past project write-ups, reports, patents.
- Transcripts / captions from your YouTube / TikTok / 小红书 (小紅書) videos — export or
  paste the text; the agent does **not** log into or scrape these platforms.

## Public links → auto-fetch

Put one URL per line in `inputs/applicant/urls.txt`. At intake the agent will try to fetch
**public** pages (GitHub, personal site, public portfolio). Login-walled pages
(LinkedIn, TikTok, 小红书) can't be fetched — paste their content as a file instead.

Every ingested item becomes a cited source, so nothing enters your profile ungrounded.
