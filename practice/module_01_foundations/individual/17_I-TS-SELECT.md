# 17 · SELECT

**Assessment** · I-TS-SELECT

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-SELECT-B01 · Basic

**Task** The grid contains one cell showing an order reference. Report the number of rows, the number of columns and the number of displayed values.

### I-TS-SELECT-B02 · Basic

**Task** A report must display a fixed welcome message once, regardless of customer volume. Describe the smallest suitable result shape.

### I-TS-SELECT-B03 · Basic

**Task** A clerk needs each product code on a separate line. Describe the result dimensions for a sample of three products with one code each.

### I-TS-SELECT-B04 · Basic

**Task** Two values must appear beside each other on one summary line. Does a grid of two rows with a single field satisfy the contract?

## Intermediate

### I-TS-SELECT-I01 · Intermediate

**Task** An approved result shows one customer per row with a name and an email. Explain whether adding a display field changes the number of customer observations.

### I-TS-SELECT-I02 · Intermediate

**Task** A task requires a heading and no data rows. Distinguish that grid from a grid with one row containing a missing value.

### I-TS-SELECT-I03 · Intermediate

**Task** A report displays a blank nickname next to a registration number. Does that row have one column or two? Explain what the blank alone cannot establish.

### I-TS-SELECT-I04 · Intermediate

**Task** A read-only retrieval shows a different heading from the original catalog entry. Identify which artifact supplies evidence of the stored name.

## Advanced

### I-TS-SELECT-A01 · Advanced

**Task** A ten-row sample contains only the word Active on every line. Contrast the displayed number of observations with the number of different visible values.

### I-TS-SELECT-A02 · Advanced

**Task** Two outputs have six populated cells each. One has three people with two attributes, the other two people with three attributes. Decide whether cell counts establish equivalent reports.

### I-TS-SELECT-A03 · Advanced

**Task** The status area reports success but the result panel is hidden. Does the message establish whether a single value or a multirow result was produced? Name the missing evidence.

### I-TS-SELECT-A04 · Advanced

**Task** A report shows customer names but no registration numbers. Can the analyst infer from repeated display names alone that a customer record was copied twice?

## Edge cases and logical traps

### I-TS-SELECT-E01 · Edge cases and logical traps

**Task** An empty grid retains two headings. A downstream reader labels it a row containing two blanks. Correct the interpretation without assuming why the grid is empty.

### I-TS-SELECT-E02 · Edge cases and logical traps

**Task** A result has a visible value but no descriptive heading. Can the displayed value still constitute a one-column result? Distinguish missing metadata from absent data.

### I-TS-SELECT-E03 · Edge cases and logical traps

**Task** An analyst changes a value in a local copy of a displayed result. Which observation would actually establish whether the original stored value had changed?

### I-TS-SELECT-E04 · Edge cases and logical traps

**Task** An audit note claims that displaying an amount twice creates two stored charges. What does the result demonstrate and what would require separate evidence?
