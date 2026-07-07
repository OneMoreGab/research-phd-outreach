# Email verification checklist

Used by `/verify`. Go through every item, in order, and print
`| Item | Pass/Fail | Evidence or required fix |`.

**Any HARD-FAIL item that fails means the draft cannot be sent as-is** — `/verify` must
produce a corrected `draft_v2.md`.

## Hard-fail items (hallucination & grounding)

| # | Item |
|---|------|
| H1 | Every factual sentence in the body is backed by an entry in the claims ledger (source ID or applicant-profile line). An unbacked factual sentence = possible hallucination = **HARD FAIL**. |
| H2 | No invented paper, quote, grant, title, or number anywhere in the draft. **HARD FAIL** if any evidence cannot be found in the cited source. |
| H3 | Every referenced paper is one the advisor **first- or last-authored** (per the source metadata). **HARD FAIL** otherwise. |
| H4 | The research question (if present) was explicitly verified by the user in `fit_report.md`. An unverified question = **HARD FAIL**. |

## Structural items

| # | Item |
|---|------|
| S1 | Subject line matches: `Prospective PhD applicant for <term> — interested in <specific area>`, with a concrete area. |
| S2 | Advisor is addressed by last name (Professor/Dr. + LastName). |
| S3 | Body is three connected short paragraphs following templates/email.md (who + why now / paper + connection + question / bring + ask + CV). |
| S4 | Body is ≤ ~150 words. |
| S5 | At most ONE research question appears. |
| S6 | CV attachment is mentioned. |
| S7 | An aligned grant/project is mentioned **if** the profile card has one (and cited in the ledger); absent otherwise. |

## Quality items

| # | Item |
|---|------|
| Q1 | No generic praise or filler flattery. |
| Q2 | The connection to the applicant's background is specific and two-sided (advisor evidence + applicant-profile line). |
| Q3 | The ask is single and concise. |
| Q4 | No unresolved `[TODO: …]` placeholders remain — if any do, flag them for the user to fill before sending. |
| Q5 | Tone matches the chosen variant and stays professional. |
