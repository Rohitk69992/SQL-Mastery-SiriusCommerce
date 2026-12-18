# Foundations and Retrieval

Choose 10–20 questions for a concept. Start with a few basics, then try intermediate, advanced and edge cases. Move on when you can explain your choices. Keep unused slots for later. No set requires full completion.

Use **SSMS 22** on the project instance. Select **SiriusCommerce** in the query editor and confirm the read-only database before working. A database is a container. The [dictionary](../../docs/dictionary.md) lists the tables inside it. See [connection settings](../../README.md#connect-in-ssms-22) and [relationships](../../docs/relationships.md). Keep submissions outside Git.

## Accelerated hands-on route

If you already understand the editor, namespaces, row grain and domains, check the active connection in set 02, then open the following sets. Return to earlier sets whenever a dependency is unfamiliar.

[02 · Database context](individual/02_I-TS-CONTEXT.md) → [17 · SELECT](individual/17_I-TS-SELECT.md) → [19 · Literal values](individual/19_I-TS-LITERAL.md) → [20 · FROM](individual/20_I-TS-SOURCE.md) → [23 · Column selection](individual/23_I-TS-PROJECT.md) → [24 · Column aliases](individual/24_I-TS-ALIAS.md) → [25 · Review](cumulative/groups_of_2/25_A-b3230c388928a3.md)

From set 26, follow the sequence below. Revisit sets 16, 18 and 21–22 to practise source naming and grid contracts.

## Complete learning sequence

Follow the numbered rows in order, sampling each review at its scheduled point. Bands are basic, intermediate, advanced and edge. The SQL count includes combined tasks with a written observation. Other tasks cover inspection, operations, debugging, result interpretation and reasoning.

| Order | Assessment | Focus | Bands B/I/A/E | SQL | Other | Available |
|---:|---|---|---:|---:|---:|---:|
| 01 | [I-TS-ENGINE](individual/01_I-TS-ENGINE.md) | Relational database engine | 3/3/3/3 | 0 | 12 | 12 |
| 02 | [I-TS-CONTEXT](individual/02_I-TS-CONTEXT.md) | Database context | 3/3/3/3 | 0 | 12 | 12 |
| 03 | [A-130661e7abae1e](cumulative/groups_of_2/03_A-130661e7abae1e.md) | Mixed review · 2 concepts | 10/10/10/10 | 0 | 40 | 40 |
| 04 | [I-TS-SCHEMA](individual/04_I-TS-SCHEMA.md) | Schemas and identifiers | 5/5/5/5 | 0 | 20 | 20 |
| 05 | [I-TS-GRAIN](individual/05_I-TS-GRAIN.md) | Rows and table grain | 5/5/5/5 | 0 | 20 | 20 |
| 06 | [A-9f2eb17af8011e](cumulative/groups_of_2/06_A-9f2eb17af8011e.md) | Mixed review · 2 concepts | 10/10/10/10 | 0 | 40 | 40 |
| 07 | [A-0cb92da927e523](cumulative/groups_of_4/07_A-0cb92da927e523.md) | Mixed review · 4 concepts | 10/10/10/10 | 0 | 40 | 40 |
| 08 | [I-TS-COLUMN](individual/08_I-TS-COLUMN.md) | Columns and domains | 5/5/5/5 | 0 | 20 | 20 |
| 09 | [I-TS-KEY](individual/09_I-TS-KEY.md) | Row identity | 6/6/6/6 | 0 | 24 | 24 |
| 10 | [A-047c7df0b7e0de](cumulative/groups_of_2/10_A-047c7df0b7e0de.md) | Mixed review · 2 concepts | 10/10/10/10 | 0 | 40 | 40 |
| 11 | [I-TS-RELATION](individual/11_I-TS-RELATION.md) | Referential relationships | 6/6/6/6 | 0 | 24 | 24 |
| 12 | [I-TS-NOTATION](individual/12_I-TS-NOTATION.md) | T-SQL comments and statement terminators | 3/3/3/3 | 0 | 12 | 12 |
| 13 | [A-e8ff075245e227](cumulative/groups_of_2/13_A-e8ff075245e227.md) | Mixed review · 2 concepts | 10/10/10/10 | 0 | 40 | 40 |
| 14 | [A-01a5072bbc25bc](cumulative/groups_of_4/14_A-01a5072bbc25bc.md) | Mixed review · 4 concepts | 10/10/10/10 | 0 | 40 | 40 |
| 15 | [A-ce31f263fcdf6e](cumulative/groups_of_8/15_A-ce31f263fcdf6e.md) | Mixed review · 8 concepts | 10/10/10/10 | 0 | 40 | 40 |
| 16 | [I-TS-NAMES](individual/16_I-TS-NAMES.md) | Multipart object names | 4/4/4/4 | 0 | 16 | 16 |
| 17 | [I-TS-SELECT](individual/17_I-TS-SELECT.md) | SELECT | 4/4/4/4 | 14 | 2 | 16 |
| 18 | [A-c7361319190d49](cumulative/groups_of_2/18_A-c7361319190d49.md) | Mixed review · 2 concepts | 10/10/10/10 | 36 | 4 | 40 |
| 19 | [I-TS-LITERAL](individual/19_I-TS-LITERAL.md) | Literal values | 5/5/5/5 | 20 | 0 | 20 |
| 20 | [I-TS-SOURCE](individual/20_I-TS-SOURCE.md) | FROM | 4/4/4/4 | 16 | 0 | 16 |
| 21 | [A-78a784161d897b](cumulative/groups_of_2/21_A-78a784161d897b.md) | Mixed review · 2 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 22 | [A-d2334c8660ec19](cumulative/groups_of_4/22_A-d2334c8660ec19.md) | Mixed review · 4 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 23 | [I-TS-PROJECT](individual/23_I-TS-PROJECT.md) | Column selection | 6/6/6/6 | 24 | 0 | 24 |
| 24 | [I-TS-ALIAS](individual/24_I-TS-ALIAS.md) | Column aliases | 5/5/5/5 | 20 | 0 | 20 |
| 25 | [A-b3230c388928a3](cumulative/groups_of_2/25_A-b3230c388928a3.md) | Mixed review · 2 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 26 | [I-TS-TA](individual/26_I-TS-TA.md) | Table aliases | 4/4/4/4 | 16 | 0 | 16 |
| 27 | [I-TS-DISTINCT](individual/27_I-TS-DISTINCT.md) | DISTINCT | 10/10/10/10 | 40 | 0 | 40 |
| 28 | [A-39af02f94dbcef](cumulative/groups_of_2/28_A-39af02f94dbcef.md) | Mixed review · 2 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 29 | [A-1394578aa1ef04](cumulative/groups_of_4/29_A-1394578aa1ef04.md) | Mixed review · 4 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 30 | [A-56e94ec1264492](cumulative/groups_of_8/30_A-56e94ec1264492.md) | Mixed review · 8 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 31 | [A-060f6861be737d](cumulative/groups_of_16/31_A-060f6861be737d.md) | Mixed review · 16 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 32 | [I-TS-ORDER](individual/32_I-TS-ORDER.md) | ORDER BY | 10/10/10/10 | 40 | 0 | 40 |
| 33 | [I-TS-TIES](individual/33_I-TS-TIES.md) | Deterministic tie breaking | 10/10/10/10 | 40 | 0 | 40 |
| 34 | [A-7bd19c3b56295f](cumulative/groups_of_2/34_A-7bd19c3b56295f.md) | Mixed review · 2 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 35 | [I-TS-TOP](individual/35_I-TS-TOP.md) | TOP | 10/10/10/10 | 40 | 0 | 40 |
| 36 | [I-TS-WITHTIES](individual/36_I-TS-WITHTIES.md) | TOP WITH TIES | 6/6/6/6 | 24 | 0 | 24 |
| 37 | [A-ba019d054b0053](cumulative/groups_of_2/37_A-ba019d054b0053.md) | Mixed review · 2 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 38 | [A-c8267e8624226a](cumulative/groups_of_4/38_A-c8267e8624226a.md) | Mixed review · 4 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 39 | [I-TS-PAGE](individual/39_I-TS-PAGE.md) | OFFSET and FETCH | 10/10/10/10 | 40 | 0 | 40 |
| 40 | [I-TS-EXPR](individual/40_I-TS-EXPR.md) | Scalar expressions | 6/6/6/6 | 24 | 0 | 24 |
| 41 | [A-01770ad2f1dff9](cumulative/groups_of_2/41_A-01770ad2f1dff9.md) | Mixed review · 2 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 42 | [I-TS-ARITH](individual/42_I-TS-ARITH.md) | Arithmetic precedence | 6/6/6/6 | 24 | 0 | 24 |
| 43 | [I-TS-ADD](individual/43_I-TS-ADD.md) | Addition | 5/5/5/5 | 20 | 0 | 20 |
| 44 | [A-8500abf6f1650d](cumulative/groups_of_2/44_A-8500abf6f1650d.md) | Mixed review · 2 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 45 | [A-fe0dac6b190546](cumulative/groups_of_4/45_A-fe0dac6b190546.md) | Mixed review · 4 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 46 | [A-a7fb5ce1691101](cumulative/groups_of_8/46_A-a7fb5ce1691101.md) | Mixed review · 8 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 47 | [I-TS-SUBTRACT](individual/47_I-TS-SUBTRACT.md) | Subtraction | 5/5/5/5 | 20 | 0 | 20 |
| 48 | [I-TS-MULTIPLY](individual/48_I-TS-MULTIPLY.md) | Multiplication | 10/10/10/10 | 40 | 0 | 40 |
| 49 | [A-16319e984e77f0](cumulative/groups_of_2/49_A-16319e984e77f0.md) | Mixed review · 2 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 50 | [I-TS-DIVIDE](individual/50_I-TS-DIVIDE.md) | Division | 10/10/10/10 | 40 | 0 | 40 |
| 51 | [I-TS-MOD](individual/51_I-TS-MOD.md) | Modulo | 5/5/5/5 | 20 | 0 | 20 |
| 52 | [A-0cdfcc837ef293](cumulative/groups_of_2/52_A-0cdfcc837ef293.md) | Mixed review · 2 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 53 | [A-94c97416b67cde](cumulative/groups_of_4/53_A-94c97416b67cde.md) | Mixed review · 4 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 54 | [I-TS-UNARY](individual/54_I-TS-UNARY.md) | Unary signs | 3/3/3/3 | 12 | 0 | 12 |
| 55 | [A-5e221b9558c76b](cumulative/groups_of_2/55_A-5e221b9558c76b.md) | Mixed review · 2 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 56 | [A-e806818ddd7b79](cumulative/groups_of_8/56_A-e806818ddd7b79.md) | Mixed review · 5 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 57 | [A-794696714c26e8](cumulative/groups_of_16/57_A-794696714c26e8.md) | Mixed review · 13 concepts | 10/10/10/10 | 40 | 0 | 40 |
| 58 | [A-2018895bb8952e](module_assessment/58_A-2018895bb8952e.md) | Module assessment | 10/10/10/10 | 40 | 0 | 40 |

## Daily revision

Keep a private log of question IDs, dates, confidence, bookmarks and next review dates. Sample without replacement among unseen IDs for each band. For example, take three basic, four intermediate, three advanced and two edge items. Set aside a separate review session for due items, weak concepts and one unfamiliar external problem. Revisit missed items after one, three and seven days, adjusting to your progress.

The [catalog](questions.jsonl) contains 1,856 records, including 1,410 query tasks. Use question ID as the stable key and content hash to detect a revised contract. Keep personal progress separate. The [checkpoint](generation_status.json) tracks publication only.
