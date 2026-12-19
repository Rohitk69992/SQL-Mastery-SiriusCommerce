# Mixed 2 · Display contracts

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Write and execute a single read-only T-SQL query per challenge. Return one row with the specified cells in order. Cell numbers denote positions. No column headings or source tables are required.

## Basic

### Q001 — Weekend capacity

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. A notice needs the text “Closed” followed by numeric zero in one row. Keep the two cells separate.

**Expected output** · Cell 1, Cell 2

### Q002 — Trial offer

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. The offer card reads “Trial”, costs exactly 0.00 at scale two and lasts 14 days. Supply those three values in order.

**Expected output** · Cell 1, Cell 2, Cell 3

### Q003 — Scanner prefix

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. Produce the text “A01” followed by its numeric aisle 1 on the same line.

**Expected output** · Cell 1, Cell 2

## Intermediate

### Q004 — Regional invoice

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. A preview receives amount 18.75, currency EUR and region Zürich. Display the region and currency before the numeric amount.

**Expected output** · Cell 1, Cell 2, Cell 3

### Q005 — Quote comparison

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. One item has a price label “5.00” and a numeric price of 5.00. Return the numeric price, then the printed label, then the unit text “each”.

**Expected output** · Cell 1, Cell 2, Cell 3

### Q006 — Gift receipt

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. Print the exact text “Sam's order”, a blank text cell of length zero and the receipt number 321, in that order.

**Expected output** · Cell 1, Cell 2, Cell 3

## Advanced

### Q007 — Catalog transfer

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. The supplier sends segment 03, item 0021 and units 4. Preserve both codes as text. Send item, units, segment and a second copy of the item code on one row.

**Expected output** · Cell 1, Cell 2, Cell 3, Cell 4

### Q008 — Regional branding

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. A brand proof needs “L'été”, “夏” and the numeric revision 2. The footer must repeat the first label exactly in a fourth cell.

**Expected output** · Cell 1, Cell 2, Cell 3, Cell 4

### Q009 — Currency precision

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. A comparison requires numeric 1.000000, its literal label “1.00”, and a numeric fee of 0.005. Preserve each printed numeric scale independently.

**Expected output** · Cell 1, Cell 2, Cell 3

## Edge

### Q010 — Blank versus printed marker

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. A legacy form distinguishes a zero-length string, one ordinary space, the text “NULL” and numeric zero. Supply one row in that order.

**Expected output** · Cell 1, Cell 2, Cell 3, Cell 4

### Q011 — Quote inside label

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. The printer must show the exact text “Buyer's “A””, followed by a text cell containing one apostrophe, then numeric 1. The inner curved quotes belong to the label.

**Expected output** · Cell 1, Cell 2, Cell 3

### Q012 — Offset labels

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. Two devices display “01:30 -04:00” and “01:30 -05:00”. Return those labels exactly as text, followed by the numeric count 2. Do not convert the labels to times.

**Expected output** · Cell 1, Cell 2, Cell 3
