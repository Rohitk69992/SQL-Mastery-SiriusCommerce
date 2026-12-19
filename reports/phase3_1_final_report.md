# Wave 1 practical remediation

[Start here](../START_HERE.md) · [Practice index](../practice/module_01_foundations/practice_index.md) · [Optional reference](../reference/optional_theory/README.md) · [Migration ledger](../curriculum/practical_migration.json)

## Scope and reconciliation

The comparison uses Git revision 1505dd3. The previous inventory is historical. Only Foundations and Retrieval has been published to the local practice tree.

| Measure | Previous | Revised |
|---|---:|---:|
| Mandatory Wave 1 cards | 1,856 | 1,008 |
| Optional cards outside the sequence | 0 | 482 |
| Wave 1 individual / cumulative sets | 29 / 28 | 20 / 18 |
| Module exams / advanced revisits | 1 / 0 | 1 / 1 |
| Mandatory Wave 1 sets | 58 | 40 |
| Mandatory course topics | 863 | 854 |
| Optional orientation topics | 0 | 9 |
| Planned sets, all 22 modules | 1,829 | 1,809 |
| Planned questions including released work | 66,292 | 65,364 |

Of the original cards, 1,410 included SQL work and 446 were verbal. The separate reference collection includes 36 hybrid tasks whose conceptual component was retained. The migration accounts for 482 optional cards, 928 distinct source IDs carried into practice and 446 source IDs retired. The two counts of 446 refer to different populations.

The 928 retained sources produced 936 cards through splits. Of these, 23 problem bodies are unchanged and 913 were edited. Another 72 are new, giving 985 new or changed bodies. All use the revised presentation. 668 practical cards kept the original question ID. Use the ledger for splits, changed IDs and revised assessment membership. An unchanged body does not imply unchanged metadata or presentation.

| Released track | Sets | Cards |
|---|---:|---:|
| Individual | 20 | 496 |
| Mixed | 18 | 432 |
| Module assessment | 1 | 40 |
| Advanced revisit | 1 | 40 |

Each band has 252 cards. Smaller sets limit repetition on narrow topics. Every card requires executing T-SQL. The 64,356 future slots are reservations. Neither future questions nor a grading service are included.

## Learning and business changes

- SELECT and supplied values come first. Source access precedes field selection. Ordering and stable keys precede bounded retrieval and paging. The revisit combines earlier ranking skills with later arithmetic. Unlock metadata conservatively includes prior lessons. It is not a minimal list of techniques for a particular answer.
- Nine orientation topics moved outside mandatory dependencies. The new schedule counts only practical topics, including pairs and larger power-of-two reviews, module boundaries and spaced returns. The module revisit becomes available after topic 20. The [rules](../curriculum/question_generation_rules.md) govern subsequent releases.
- Removed verbal follow-ups, isolated numeric-code interpretation, and condensed repeated field-role, profile, ranking and comparison drills. Mixed cards specify the result contract. Prompt length and reasoning difficulty remain distinct, especially in the first lessons.
- Kept offered discounts separate from redemptions, line discounts separate from per-unit prices and signed credits separate from unsigned amounts. Corrected misleading captions for invoices, loyalty postings, exchange rates, order lines and baskets. Aligned the stock illustration with its six-unit capacity.
- Resolved a heading parser failure for a possessive label. A proposed second page of distinct campaign dates had no witness because 30 campaigns shared a date. Replaced that requirement with an observed coupon combination. Removed a stale draft and corrected the first-band parser.

## Verification and limits

The full pass initially succeeded on 1,006 of 1,008 private queries. After targeted corrections, **1,008 of 1,008** final card and query hash pairs have passing SQL Server execution records. This includes the corrected illustration. Intermediate versions do not increase coverage.

Validation used read-only SiriusCommerce on SQLEXPRESS02 at compatibility level 170. The baseline stayed read-only and the 62 table identities, creation and modification timestamps and row counts matched the snapshot of 4,936,135 rows. All 77 foreign keys matched the relationship reference. No rebuild or baseline writes were performed.

Private checks covered permitted syntax, source fields, projection widths and labels, execution and cardinality. They evaluated table results with count and checksum checks, including ordering keys and page boundaries where applicable. There were 47 supplied-value cases, 85 expanded tie cutoffs and seven empty outputs. Execution demonstrates a working query on this snapshot. It cannot certify every interpretation of the prose, a learner submission or every future dataset. Private queries, logs and results are excluded from Git.

| Similarity signal | Before | After |
|---|---:|---:|
| Normalized template groups | 14 | 5 |
| Repeated phrase groups | 587 | 191 |
| Near-match candidate pairs | 635 | 1,107 |

Nine fewer template groups and 396 fewer phrase groups were detected. Shorter ranked extraction and pagination prompts increased pairwise similarity. Some drills still share a reasoning pattern. The three signals overlap and do not measure unique educational problems. Complete semantic deduplication remains unproven.

The full regression run passed 85 tests. Six focused tests passed after correction. Curriculum checks covered 2,020 prerequisite links and 947 checkpoint obligations. Practice checks covered the catalog, hashes, files, relative links, schema references and difficulty allocation with zero errors and the three advisories above.

The security scan checked ignore parity, protected-file exclusions, working files, staged blobs and 267 reachable pre-checkpoint Git objects. Fourteen ignored-path probes passed. No configured secret pattern matched. Database checks found guest access disabled, no trust or database chaining and an encrypted local connection. Pattern scanning cannot exclude every possible secret. No history was rewritten or remote update requested.

## Sample problems

These links open the released cards with their table definitions and output contracts.

- [Dispatch heartbeat](../practice/module_01_foundations/individual/01_select.md#basic) · Basic Q001. Return one numeric cell containing 1 without reading stored records.
- [Department directory](../practice/module_01_foundations/individual/04_from.md#basic) · Basic Q001. Return all departments in catalog column order, even units with no staff.
- [Repricing budget](../practice/module_01_foundations/individual/19_top.md#intermediate) · Intermediate Q011. Allocate 0.25% of price history, rounding the row count upward. Prioritize increasing product ID and decreasing record ID.
- [Line pricing](../practice/module_01_foundations/individual/35_division.md#advanced) · Advanced Q021. Express each line discount per unit and as a fraction of the unit price.
- [Refunds](../practice/module_01_foundations/individual/35_division.md#edge) · Edge Q031. Share signed credits across three cost centers, preserving signs and sub-cent precision.
