# 19 · Literal values

**Assessment** · I-TS-LITERAL

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-LITERAL-B01 · Basic

**Task** A dispatch screen needs a static readiness banner. Return one row with text “Ready”. No source records are needed.

### I-TS-LITERAL-B02 · Basic

**Task** Prepare the integer starting balance for a new rewards scheme. Return one row with number 0. No source records are needed.

### I-TS-LITERAL-B03 · Basic

**Task** A temporary price card must preserve cents. Return one row with the exact decimal value 12.50, retaining two fractional places. No source records are needed.

### I-TS-LITERAL-B04 · Basic

**Task** A postal label must retain all five positions. Return one row with text “00127”. No source records are needed.

### I-TS-LITERAL-B05 · Basic

**Task** Pair the currency label with an exact positive trial amount. Return one row with text “USD”, then number 19.95. No source records are needed.

## Intermediate

### I-TS-LITERAL-I01 · Intermediate

**Task** Prepare a welcome badge for a name containing an apostrophe. Return one row with text “O'Neil”. No source records are needed.

### I-TS-LITERAL-I02 · Intermediate

**Task** Retain the non-Latin script on a destination sign. Return one row with text “東京”. No source records are needed.

### I-TS-LITERAL-I03 · Intermediate

**Task** Supply both the printed size code and its numeric interpretation. Return one row with text “007”, then number 7. No source records are needed.

### I-TS-LITERAL-I04 · Intermediate

**Task** The review team needs a percentage label next to its fractional value. Return one row with text “5%”, then number 0.05. No source records are needed.

### I-TS-LITERAL-I05 · Intermediate

**Task** A time label must remain text, including the leading zero. Return one row with text “09:05”. No source records are needed.

## Advanced

### I-TS-LITERAL-A01 · Advanced

**Task** A bilingual display includes a quote within a name. Return one row with text “Zoë O'Connor”, then text “李”. No source records are needed.

### I-TS-LITERAL-A02 · Advanced

**Task** Release labels have a dot but are not decimal amounts. Return one row with text “2.10”, then text “2.1”. No source records are needed.

### I-TS-LITERAL-A03 · Advanced

**Task** The form has an unfilled notes field between two required markers. Return one row with text “Begin”, then empty text (zero characters), then text “End”. No source records are needed.

### I-TS-LITERAL-A04 · Advanced

**Task** Preserve a fractional rate and a separate key that looks numeric. Return one row with text “0001”, then number 0.000125. No source records are needed.

### I-TS-LITERAL-A05 · Advanced

**Task** Create a static leap-day caption beside its locale-neutral compact spelling. Return one row with text “29 Feb 2024”, then text “20240229”. No source records are needed.

## Edge cases and logical traps

### I-TS-LITERAL-E01 · Edge cases and logical traps

**Task** The export uses the word NULL as a visible status label. Return one row with text “NULL”. No source records are needed.

### I-TS-LITERAL-E02 · Edge cases and logical traps

**Task** Distinguish zero characters, a single blank and a textual zero. Return one row with zero-character text, then exactly one ordinary space, then the character 0 as text. No source records are needed.

### I-TS-LITERAL-E03 · Edge cases and logical traps

**Task** A stress-test label contains punctuation that must survive unchanged. Return one row with text “%_[]#&!”. No source records are needed.

### I-TS-LITERAL-E04 · Edge cases and logical traps

**Task** Store a visible pair of adjacent apostrophes inside a label. Return one row with text “A''B”. No source records are needed.

### I-TS-LITERAL-E05 · Edge cases and logical traps

**Task** A customer display is case sensitive and retains accents. Return one row with text “JOSE”, then text “jose”, then text “José”. No source records are needed.
