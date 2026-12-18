# 54 · Unary signs

**Assessment** · I-TS-UNARY

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-UNARY-B01 · Basic

**Task** The customer statement presents a negative ledger credit with its sign reversed. Use finance.Refunds. Return Id, Amount, followed by the reversed refund.

### I-TS-UNARY-B02 · Basic

**Task** Prepare the exact reversing inventory posting without changing the ledger. Use inventory.Movements. Return Id, QtyDelta, followed by the counter-posting.

### I-TS-UNARY-B03 · Basic

**Task** Represent the face value as a negative obligation on a buyer’s statement. Use finance.Invoices. Return Id, Amount, followed by the obligation.

## Intermediate

### I-TS-UNARY-I01 · Intermediate

**Task** Test a sign-preserving positive operator on held quantities, including empty sites. Use inventory.Inventory. Return Id, OnHand, followed by the explicitly signed source value.

### I-TS-UNARY-I02 · Intermediate

**Task** A receipt presents a stored discount as a negative adjustment. Use sales.OrderItems. Return Id, Discount, followed by the discount display value.

### I-TS-UNARY-I03 · Intermediate

**Task** Express each credit ceiling from the opposite accounting perspective. Missing ceilings must remain missing. Use core.Customers. Return Id, CreditLimit, followed by the opposite-signed exposure.

## Advanced

### I-TS-UNARY-A01 · Advanced

**Task** For an audit, show a tender reversal and the outcome of reversing that reversal. Use finance.Payments. Return Id, Amount, followed by the reversal, then the second reversal.

### I-TS-UNARY-A02 · Advanced

**Task** Keep both an explicitly positive sign operator and a negating sign operator on each movement, including outbound changes. Use inventory.Movements. Return Id, QtyDelta, followed by the first result, then the second result.

### I-TS-UNARY-A03 · Advanced

**Task** A statement renderer treats an explicit positive prefix as a sign operation. Compare it to two consecutive sign reversals on stored credits. Use finance.Refunds. Return Id, Amount, followed by the explicitly prefixed refund, then the twice-reversed amount.

## Edge cases and logical traps

### I-TS-UNARY-E01 · Edge cases and logical traps

**Task** The time bank shows work as a debit. Retain the observed zero-minute shift without inventing a deficit. Use hr.Attendance. Return Id, MinutesWorked, followed by the signed time debit.

### I-TS-UNARY-E02 · Edge cases and logical traps

**Task** Produce both debit and credit presentations of the recorded per-unit price, including a one-cent price. Use catalog.PriceHistory. Return Id, UnitPrice, followed by the unchanged positive presentation, then the negative presentation.

### I-TS-UNARY-E03 · Edge cases and logical traps

**Task** A ceiling can be NULL, zero or an outlier. Report the negated value alongside its sign-restored version without substituting defaults. Use core.Customers. Return Id, CreditLimit, followed by the reversed limit, then the restored limit.
