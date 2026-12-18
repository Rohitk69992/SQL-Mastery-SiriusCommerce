# Phase 3 · Wave 1 validation

[Practice index](../practice/module_01_foundations/practice_index.md) · [Progress](phase3_wave01_progress.md) · [Completion report](phase3_wave01_final_report.md)

## Scope and evidence

| Check | Result |
|---|---|
| Release order | All 58 entries match the Phase 2 assessment manifest through position 29 |
| Question IDs | 1,856 unique slots, with each assessment ID, band and within-band number preserved |
| Packaging | All scheduled files, index targets, headings, environment statements and assessment file hashes verified |
| Query exercises | 1,360 private executions on the read-only baseline, including evaluation over the full result sets |
| Inspection and interpretation | 496 tasks checked against the relevant catalog, connection facts, supplied observations or notation scenarios |
| Database regression | 80 tests passed, including seeded edge cases and integrity checks |
| Remaining failures | 0 |

The pilot comprised the first two individual assessments and their shared review, with 64 questions. Subsequent releases followed the scheduled order. Every assessment was checked against its membership and prerequisite closure. A final pass compared the rendered questions with their saved slots and checked the query features against the permitted concepts.

The baseline was SiriusCommerce on SQL Server Express 17.0.1000.7, compatibility level 170. The read-only guard passed before and after release checks. The live catalog matched the documented 62 tables and 77 foreign keys. The final row count remained 4,936,135. No reseeding or DDL was required.

## Review findings

- A draft for set 56 required addition outside its prerequisite closure. Preflight stopped the release. The revised set and related arithmetic tasks passed the final operator checks. The arithmetic precedence objective explicitly includes grouping addition and multiplication.
- Duplicate review initially flagged 19 overlapping slots in sets 37 and 38, including exact repeated query forms and changes confined to limits. Those slots received different decisions. A broader review flagged another 14 arithmetic pairs for similar calculations. Their revised requirements distinguish the business outcomes.
- Final scans found zero repeated normalized prompts, identical private queries or limit-only query variants. No constant-only query variants remained from the column-selection assessment onward. Literal and source exercises were reviewed in the context of their requested values and layouts.
- Four draft cutoffs did not split an actual tie group. After correction all 97 tie-inclusive tasks expanded at the boundary. Seven zero-capacity or exhausted-page requests returned an empty result with columns.
- Review covered missing values, empty and padded text, case and accent comparisons, repeated occurrences, numeric precision, date and time boundaries, signed quantities and arithmetic grouping. Questions that require a stable slice specify a complete priority order. Other tasks allow equivalent peer orders or equivalent text representatives where appropriate.

## Limits of the checks

Query execution and full-result checks establish executable examples and exercise the baseline data. They do not establish that every valid learner response has been enumerated. The 496 inspection tasks have no required query submission. Scenario review used the stated facts and catalog evidence, with sampled editorial review of the rendered wording. Some exercises share a format. Automated duplicate checks cannot rule out every semantically similar problem.

Validation materials, private queries and logs stay outside the tracked files. No answer key or grading system is included.
