---
description: Stage 1 — clean the raw materials for one advisor and assign stable source IDs
argument-hint: <advisor-slug>
---

# /intake $ARGUMENTS

You are running **Stage 1 (intake)** of the phd-outreach-agent pipeline for advisor slug
`$ARGUMENTS`. Follow CLAUDE.md's golden rules. This stage collects and cleans sources
only — do NOT interpret research themes, assess fit, or draft anything yet.

## Source adapter

This stage is a pluggable "source adapter". The **default adapter (the only one built)**
reads local files from `inputs/$ARGUMENTS/`.

<!--
  ADAPTER NOTE: an optional future adapter could pull sources from OpenAlex or
  Semantic Scholar (query by advisor name/ORCID, fetch metadata + abstracts, and write
  them through the exact same S*.md contract below). Do NOT build that now — the
  contract is the extension point, not this file's internals.
-->

## Steps

1. **Read every file** in `inputs/$ARGUMENTS/`. If the directory is missing or empty,
   stop and tell the user what to put there (homepage saves, paper abstracts, lab pages,
   CVs, news posts — any format).
2. **Extract clean text** from each file: strip HTML tags, navigation, cookie banners,
   scripts, and boilerplate. Keep the substantive content verbatim — do not paraphrase,
   summarize, or reorder it.
3. **Assign stable source IDs** S1, S2, … in a deterministic order (sort input filenames
   alphabetically). If `memory/advisors/$ARGUMENTS/sources/` already exists, keep
   existing IDs stable and append new sources with the next free IDs — never renumber.
4. **Record metadata** for each source:
   - `type` (homepage | paper | lab-page | cv | news | other)
   - `title`
   - `year` (only if stated in the source; otherwise `unknown`)
   - `path` (the original file under `inputs/$ARGUMENTS/`)
   - for papers: the full author list as printed, and this advisor's author position
     (`first` | `last` | `middle` | `unknown`)
5. **Write one file per source** to `memory/advisors/$ARGUMENTS/sources/S<n>.md`:

   ```markdown
   ---
   id: S1
   type: paper
   title: <title as printed>
   year: 2025
   path: inputs/$ARGUMENTS/<original-file>
   authors: [<full list as printed>]        # papers only
   advisor_author_position: last            # papers only
   ---

   <clean extracted text>
   ```

6. **Write `memory/advisors/$ARGUMENTS/sources/index.md`** with a table:
   `| ID | Type | Title | Year | Advisor author position | Original path |`
7. **Log it**: update the row for `$ARGUMENTS` in `memory/lessons.md`.

## Finish

Report how many sources were ingested and any files you could not parse. Tell the user
the next step is `/extract $ARGUMENTS`.
