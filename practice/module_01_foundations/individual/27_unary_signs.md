# Unary signs

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Refunds · Amount sign convention

**Difficulty** · Basic

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. The customer statement presents a negative ledger credit with its sign reversed. Return Id, Amount, followed by the reversed refund.

**Expected output** · Id → Amount → reversed refund

### Q002 — Warehouse postings · Qty Delta sign convention

**Difficulty** · Basic

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. Prepare the exact reversing inventory posting without changing the ledger. Return Id, QtyDelta, followed by the counter-posting.

**Expected output** · Id → QtyDelta → counter-posting

### Q003 — Issued bills · Amount sign convention

**Difficulty** · Basic

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Represent the face value as a negative obligation on a buyer’s statement. Return Id, Amount, followed by the obligation.

**Expected output** · Id → Amount → obligation

## Intermediate

### Q004 — Stock coverage · On Hand sign convention

**Difficulty** · Intermediate

**Source** · `inventory.Inventory` · `Id int` · `OnHand int`

**Problem** · Write a query. Test a sign-preserving positive operator on held quantities, including empty sites. Return Id, OnHand, followed by the explicitly signed source value.

**Expected output** · Id → OnHand → explicitly signed source value

### Q005 — Line pricing · Discount sign convention

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Discount decimal(19,2)`

**Problem** · Write a query. A receipt presents a stored discount as a negative adjustment. Return Id, Discount, followed by the discount display value.

**Expected output** · Id → Discount → discount display value

### Q006 — Customer profiles · Credit Limit sign convention

**Difficulty** · Intermediate

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Express each credit ceiling from the opposite accounting perspective. Missing ceilings must remain missing. Return Id, CreditLimit, followed by the opposite-signed exposure.

**Expected output** · Id → CreditLimit → opposite-signed exposure

## Advanced

### Q007 — Tender attempts · Amount sign convention

**Difficulty** · Advanced

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. For an audit, show a tender reversal and the outcome of reversing that reversal. Return Id, Amount, followed by the reversal, then the second reversal.

**Expected output** · Id → Amount → reversal → second reversal

### Q008 — Warehouse postings · Qty Delta sign convention

**Difficulty** · Advanced

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. Keep both an explicitly positive sign operator and a negating sign operator on each movement, including outbound changes. Return Id, QtyDelta, followed by the first result, then the second result.

**Expected output** · Id → QtyDelta → first result → second result

### Q009 — Refunds · Amount sign convention

**Difficulty** · Advanced

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A statement renderer treats an explicit positive prefix as a sign operation. Compare it to two consecutive sign reversals on stored credits. Return Id, Amount, followed by the explicitly prefixed refund, then the twice-reversed amount.

**Expected output** · Id → Amount → explicitly prefixed refund → twice-reversed amount

## Edge

### Q010 — Shift records · Minutes Worked sign convention

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. The time bank shows work as a debit. Retain the observed zero-minute shift without inventing a deficit. Return Id, MinutesWorked, followed by the signed time debit.

**Expected output** · Id → MinutesWorked → signed time debit

### Q011 — Catalog pricing · Unit Price sign convention

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Produce both debit and credit presentations of the recorded per-unit price, including a one-cent price. Return Id, UnitPrice, followed by the unchanged positive presentation, then the negative presentation.

**Expected output** · Id → UnitPrice → unchanged positive presentation → negative presentation

### Q012 — Customer profiles · Credit Limit sign convention

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. A ceiling can be NULL, zero or an outlier. Report the negated value alongside its sign-restored version without substituting defaults. Return Id, CreditLimit, followed by the reversed limit, then the restored limit.

**Expected output** · Id → CreditLimit → reversed limit → restored limit
