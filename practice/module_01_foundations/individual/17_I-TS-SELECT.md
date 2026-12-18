# 17 · SELECT

**Assessment** · I-TS-SELECT

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

**Contract** · Write one query per grid request. Each printed digit is supplied as an atomic numeric input. No stored data, calculations or custom headings are required. For observation-only items, report the evidence in words.

## Basic

### I-TS-SELECT-B01 · Basic

**Task** A service probe accepts one row with a single numeric cell containing 1.

### I-TS-SELECT-B02 · Basic

**Task** A service has capacity for 8 sessions. Deliver that capacity in a single numeric cell and state the grid dimensions.

### I-TS-SELECT-B03 · Basic

**Task** Two independent line checks belong side by side. Deliver one row with 1 on the left and 0 on the right.

### I-TS-SELECT-B04 · Basic

**Task** A report uses a three-position scale. Return a single row containing 2, 1 and 3 in display order.

## Intermediate

### I-TS-SELECT-I01 · Intermediate

**Task** A warehouse scanner compares duplicate readings in separate slots. Deliver a row with 4 twice. Record how many columns the grid retains.

### I-TS-SELECT-I02 · Intermediate

**Task** The transport protocol lists a retry limit of 3 before an enable flag of 1, but the screen needs the flag first. Return one screen row.

### I-TS-SELECT-I03 · Intermediate

**Task** The first and last control cells must agree. Return the single-row sequence 6, 0, 6 and record whether the middle cell is blank.

### I-TS-SELECT-I04 · Intermediate

**Task** A form has two panels. The first shows 8 and 5, the second mirrors their order. Deliver one four-cell row in panel order.

## Advanced

### I-TS-SELECT-A01 · Advanced

**Task** A source card lists site 4, lane 2 and region 9. Supply one row in region, site, lane order. Append a copy of the lane as the receiving control. Identify the two positions that should agree.

### I-TS-SELECT-A02 · Advanced

**Task** Two one-cell reports contain 3 and 7. Produce a single comparison grid in reverse report order and describe why two separate grids would fail the contract.

### I-TS-SELECT-A03 · Advanced

**Task** A receipt printer expects the numeric cells 1, 0 and 5 in one row. A prototype displays the single number 105. Deliver the corrected grid and state which dimension changed.

### I-TS-SELECT-A04 · Advanced

**Task** An audit record contains flags 0 and 1 for open and closed. Show closed, open, closed, open across one row. Explain whether repeated flags create additional observations.

## Edge cases and logical traps

### I-TS-SELECT-E01 · Edge cases and logical traps

**Task** A monitor treats an empty grid as a failure. Its success row contains a numeric zero followed by a live flag of 1 and a final zero checksum. Explain how the receiver can distinguish a missing row from the zero cell.

### I-TS-SELECT-E02 · Edge cases and logical traps

**Task** A result has a visible value but no descriptive heading. Can the displayed value still constitute a one-column result? Distinguish missing metadata from absent data.

### I-TS-SELECT-E03 · Edge cases and logical traps

**Task** A reader claims the repeated cells 7, 7 and 7 constitute three transactions. Reproduce the three adjacent cells in one row and explain what this display establishes about stored transactions.

### I-TS-SELECT-E04 · Edge cases and logical traps

**Task** An audit note claims that displaying an amount twice creates two stored charges. What does the result demonstrate and what would require separate evidence?
