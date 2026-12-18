# 51 · Modulo

**Assessment** · I-TS-MOD

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-MOD-B01 · Basic

**Task** After filling complete boxes of eight, determine how many units remain loose. Use inventory.Inventory. Return Id, OnHand, followed by the loose units.

### I-TS-MOD-B02 · Basic

**Task** Each complete hour is billed separately. Identify the remaining minutes outside full hours. Use hr.Attendance. Return Id, MinutesWorked, followed by the extra minutes.

### I-TS-MOD-B03 · Basic

**Task** Separate the part of a supplier timeline that falls beyond completed seven-day blocks. Use inventory.Suppliers. Return Id, LeadDays, followed by the remaining days.

### I-TS-MOD-B04 · Basic

**Task** Rewards issue one voucher per hundred points. Determine how many points carry forward. Use core.LoyaltyTransactions. Return Id, Points, followed by the unused points.

### I-TS-MOD-B05 · Basic

**Task** Assign buyers to a stable zero-based pool of sixteen processing lanes using their customer number. Use sales.Orders. Return Id, CustomerId, followed by the lane number.

## Intermediate

### I-TS-MOD-I01 · Intermediate

**Task** Prepare items in pairs. Determine the number of unpaired units, retaining zero for an exact pairing. Use sales.CartItems. Return Id, Qty, followed by the number left unmatched.

### I-TS-MOD-I02 · Intermediate

**Task** Rotate onboarding duty through five desks using each employee’s positive identifier, with an exact multiple assigned to desk zero. Use hr.Employees. Return Id, followed by the desk index.

### I-TS-MOD-I03 · Intermediate

**Task** A three-unit pack receives a single seal. Identify units outside completed packs. Use sales.OrderItems. Return Id, Qty, followed by the uncovered quantity.

### I-TS-MOD-I04 · Intermediate

**Task** Calculate the portion of each tender below the whole-dollar component in USD. Use finance.Payments. Return Id, Amount, followed by the fractional currency component.

### I-TS-MOD-I05 · Intermediate

**Task** Compare routing by purchase number against routing by the variant identifier within the same three-lane zero-based system. Use inventory.PurchaseOrderItems. Return Id, PurchaseOrderId, VariantId, followed by the purchase lane, then the lane from the variant identifier.

## Advanced

### I-TS-MOD-A01 · Advanced

**Task** Packing capacity varies by site position. One full package contains the positive reorder quantity. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by the unpacked units.

### I-TS-MOD-A02 · Advanced

**Task** A review desk uses the residual of each known limit after USD 100 tranches. Preserve missing limits. Use core.Customers. Return Id, CreditLimit, followed by the unallocated amount.

### I-TS-MOD-A03 · Advanced

**Task** A sales feed checks the cents component of the unit price using whole-dollar increments. Do not convert the amount into whole cents. Use sales.OrderItems. Return Id, UnitPrice, followed by the residual in dollars.

### I-TS-MOD-A04 · Advanced

**Task** A routing register assigns each address to a zero-based four-way cycle. A parallel register uses the buyer instead. Use core.Addresses. Return Id, CustomerId, followed by the address route, then the buyer route.

### I-TS-MOD-A05 · Advanced

**Task** A legacy printer recognizes complete ten-point discount steps. Preserve the additional percentage points separately. Use marketing.Coupons. Return Id, PercentOff, followed by the extra points.

## Edge cases and logical traps

### I-TS-MOD-E01 · Edge cases and logical traps

**Task** Divide changes into groups of twelve units. Retain the SQL Server sign convention for the leftover signed change. Use inventory.Movements. Return Id, QtyDelta, followed by the signed remainder.

### I-TS-MOD-E02 · Edge cases and logical traps

**Task** Separate a negative tender credit into five-dollar blocks and its signed residual. Only the residual is required. Use finance.Refunds. Return Id, Amount, followed by the signed residual in dollars.

### I-TS-MOD-E03 · Edge cases and logical traps

**Task** Check sampled shifts against 45-minute sessions. Show whole sessions and unused minutes even for zero-minute observations. Use hr.Attendance. Return Id, MinutesWorked, followed by the full sessions, then the leftover minutes.

### I-TS-MOD-E04 · Edge cases and logical traps

**Task** Replayed files can contain duplicate raw records. Route each received occurrence by its own internal identity into three zero-based queues. Use staging.RawRecords. Return Id, followed by the assigned occurrence queue.

### I-TS-MOD-E05 · Edge cases and logical traps

**Task** Use the strictly positive reorder quantity as the variable package size. Compare leftover units with those under a fixed five-unit package. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by the policy remainder, then the fixed remainder.
