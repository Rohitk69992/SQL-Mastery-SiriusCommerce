# Literal values

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Write and execute a single read-only T-SQL query per challenge. Return one row with the specified cells in order. Cell numbers denote positions. No column headings or source tables are required.

## Basic

### Q001 — Readiness banner

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. A dispatch screen needs a static readiness banner. Return one row with text “Ready”.

**Expected output** · Cell 1

### Q002 — Numeric zero

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. Prepare the integer starting balance for a new rewards scheme. Return one row with number 0.

**Expected output** · Cell 1

### Q003 — Receipt amount

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. A temporary price card must preserve cents. Return one row with the exact decimal value 12.50, retaining two fractional places.

**Expected output** · Cell 1

### Q004 — Customer code

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. A postal label must retain all five positions. Return one row with text “00127”.

**Expected output** · Cell 1

### Q005 — Currency pair

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. Pair the currency label with an exact positive trial amount. Return one row with text “USD”, then number 19.95.

**Expected output** · Cell 1, Cell 2

## Intermediate

### Q006 — Customer surname

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. Prepare a welcome badge for a name containing an apostrophe. Return one row with text “O'Neil”.

**Expected output** · Cell 1

### Q007 — International city

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. Retain the non-Latin script on a destination sign. Return one row with text “東京”.

**Expected output** · Cell 1

### Q008 — Two representations

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. Supply both the printed size code and its numeric interpretation. Return one row with text “007”, then number 7.

**Expected output** · Cell 1, Cell 2

### Q009 — Discount scale

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. The review team needs a percentage label next to its fractional value. Return one row with text “5%”, then number 0.05.

**Expected output** · Cell 1, Cell 2

### Q010 — Clock label

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. A time label must remain text, including the leading zero. Return one row with text “09:05”.

**Expected output** · Cell 1

## Advanced

### Q011 — Bilingual card

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. A bilingual display includes a quote within a name. Return one row with text “Zoë O'Connor”, then text “李”.

**Expected output** · Cell 1, Cell 2

### Q012 — Release numbers

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. Release labels have a dot but are not decimal amounts. Return one row with text “2.10”, then text “2.1”.

**Expected output** · Cell 1, Cell 2

### Q013 — Empty separator

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. The form has an unfilled notes field between two required markers. Return one row with text “Begin”, then empty text (zero characters), then text “End”.

**Expected output** · Cell 1, Cell 2, Cell 3

### Q014 — Reference and rate

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. Preserve a fractional rate and a separate key that looks numeric. Return one row with text “0001”, then number 0.000125.

**Expected output** · Cell 1, Cell 2

### Q015 — Leap day labels

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. Create a static leap-day caption beside its locale-neutral compact spelling. Return one row with text “29 Feb 2024”, then text “20240229”.

**Expected output** · Cell 1, Cell 2

## Edge

### Q016 — Missing-value spelling

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. The export uses the word NULL as a visible status label. Return one row with text “NULL”.

**Expected output** · Cell 1

### Q017 — Whitespace control

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. Distinguish zero characters, a single blank and a textual zero. Return one row with zero-character text, then exactly one ordinary space, then the character 0 as text.

**Expected output** · Cell 1, Cell 2, Cell 3

### Q018 — Pattern characters

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. A stress-test label contains punctuation that must survive unchanged. Return one row with text “%_[]#&!”.

**Expected output** · Cell 1

### Q019 — Consecutive apostrophes

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. Display a visible pair of adjacent apostrophes inside a label. Return one row with text “A''B”.

**Expected output** · Cell 1

### Q020 — Accented names

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. A customer display is case sensitive and retains accents. Return one row with text “JOSE”, then text “jose”, then text “José”.

**Expected output** · Cell 1, Cell 2, Cell 3
