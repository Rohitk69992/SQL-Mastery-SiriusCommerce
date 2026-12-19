# SELECT

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Write and execute a single read-only T-SQL query per challenge. Return one row with the specified cells in order. Cell numbers denote positions. No column headings or source tables are required.

## Basic

### Q001 — Dispatch heartbeat

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. A warehouse monitor expects a single row with one numeric cell containing 1 when its connection is active. Produce that response without reading stored records.

**Expected output** · Cell 1

### Q002 — Packing limits

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. A packing station accepts a minimum of 2 and a maximum of 8 parcels per tray. Return the minimum followed by the maximum in one row.

**Expected output** · Cell 1, Cell 2

### Q003 — Two empty lanes

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. A new shift starts with zero pending jobs in each of two lanes. Return both numeric counters side by side.

**Expected output** · Cell 1, Cell 2

## Intermediate

### Q004 — Reordered shipping label

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. A scanner receives region 7, aisle 12 and bay 3. Its display expects bay, region and aisle in one row.

**Expected output** · Cell 1, Cell 2, Cell 3

### Q005 — Receiver copy

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. A handoff carries store 6 and route 2. The final cell must repeat the store so a receiver can verify both ends. Deliver one row.

**Expected output** · Cell 1, Cell 2, Cell 3

### Q006 — Night shift

**Difficulty** · Intermediate

**Source** · No table · supplied values only

**Problem** · Write a query. Two shifts overlap midnight. Return their starting hours 22 and 6 in operational order, night shift first, followed by the next scheduled break hour 2.

**Expected output** · Cell 1, Cell 2, Cell 3

## Advanced

### Q007 — Parcel manifest

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. The inbound fields are carrier 4, dock 8, sector 3 and manifest version 9. Produce one row with the version first, omit the dock, and place the sector before the carrier.

**Expected output** · Cell 1, Cell 2, Cell 3

### Q008 — Mirrored shelf

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. Facing shelves are arranged as 4, 7 and 9 on the outbound side and in reverse on the return side. Produce both sides in one six-cell row.

**Expected output** · Cell 1, Cell 2, Cell 3, Cell 4, Cell 5, Cell 6

### Q009 — Control panel

**Difficulty** · Advanced

**Source** · No table · supplied values only

**Problem** · Write a query. The active flag is 1, the error counter is 0 and the ready flag is 1. The console requires the error counter between the flags and a second copy of that counter at the end.

**Expected output** · Cell 1, Cell 2, Cell 3, Cell 4

## Edge

### Q010 — Zero stock message

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. A bin has zero available units and a reorder threshold of 6. Return the available balance and threshold in separate numeric cells. The empty bin must produce a row.

**Expected output** · Cell 1, Cell 2

### Q011 — Split scan

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. A scanner treats 105 as three separate numeric positions. Deliver one row retaining the middle zero and the original position order.

**Expected output** · Cell 1, Cell 2, Cell 3

### Q012 — Identical readings

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. Three independent probes each report 7. The import format requires one reading per column in a single row. Preserve all three readings.

**Expected output** · Cell 1, Cell 2, Cell 3
