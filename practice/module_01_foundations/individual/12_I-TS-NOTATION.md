# 12 · T-SQL comments and statement terminators

**Assessment** · I-TS-NOTATION

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

## Basic

### I-TS-NOTATION-B01 · Basic

**Task** On a printed script, identify which part of a line is commentary when the line reads “`report ; -- internal note`”. Treat report as a placeholder.

### I-TS-NOTATION-B02 · Basic

**Task** A script outline has two work units separated by a semicolon. Mark the boundary on the outline “unit A ; unit B”.

### I-TS-NOTATION-B03 · Basic

**Task** An editor contains only “`/* reviewed */`”. How many executable work units does this document represent?

## Intermediate

### I-TS-NOTATION-I01 · Intermediate

**Task** A label follows a double hyphen and the next work unit begins on a new line. Determine whether the label and the new unit have the same active status.

### I-TS-NOTATION-I02 · Intermediate

**Task** A reviewer wraps two lines in a single block comment. What text remains active if the boundary markers surround both lines completely?

### I-TS-NOTATION-I03 · Intermediate

**Task** The outline “`A ; /* B ; */ C ;`” uses letters for complete work units. List the active units in execution order.

## Advanced

### I-TS-NOTATION-A01 · Advanced

**Task** Two work units are separated by a semicolon inside a comment. Can that mark separate executable work outside the comment? Explain.

### I-TS-NOTATION-A02 · Advanced

**Task** A script banner begins before the first work unit and ends halfway down the page. Identify which region must be inspected to determine the first active text.

### I-TS-NOTATION-A03 · Advanced

**Task** A copied script places a formerly separate work unit at the end of a line after a comment marker. Identify the impact on the active text.

## Edge cases and logical traps

### I-TS-NOTATION-E01 · Edge cases and logical traps

**Task** A block comment is missing its closing marker. Classify the outline as complete or incomplete for execution and state the defect.

### I-TS-NOTATION-E02 · Edge cases and logical traps

**Task** A reviewer counts three semicolons in the margin notes. Can this count establish that three work units execute? Give the reason.

### I-TS-NOTATION-E03 · Edge cases and logical traps

**Task** An editor selection contains only the middle of a comment and omits both markers. Does the full document’s commentary status alone establish how the selected text is parsed?
