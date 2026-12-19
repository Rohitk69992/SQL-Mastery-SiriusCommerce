# Mixed 2 · Ledger corrections

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Refund cancellation · Amount Refund cancellation

**Difficulty** · Basic

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. The ledger cancels a refund and credits one additional dollar to the customer. Return Id, original Amount and the combined signed adjustment made by the ledger.

**Expected output** · Id → Amount → Value 3

### Q002 — Corrected dispatch · Qty Delta Corrected dispatch

**Difficulty** · Basic

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. A count correction adds two units to each signed posting. Return Id, the original quantity and the reversal of the corrected quantity.

**Expected output** · Id → QtyDelta → Value 3

### Q003 — Balance after a fee · Amount Balance after a fee

**Difficulty** · Basic

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Show invoice Id, the positive invoice face amount including USD 4 and a balancing entry for that same amount.

**Expected output** · Id → Value 2 → Value 3

### Q004 — Onboarding credits · Monthly Fee Onboarding credits

**Difficulty** · Basic

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. An incentive offsets an entire monthly fee and an additional USD 3. Give plan Id and the signed credit.

**Expected output** · Id → Value 2

## Intermediate

### Q005 — Price protection · Unit Price Price protection

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. A one-unit protection policy credits the unit price and the full line discount as two benefits. Return Id, the sum of benefits as a positive value, then the combined negative posting.

**Expected output** · Id → Value 2 → Value 3

### Q006 — Reversal fee · Amount Reversal fee

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A reversed payment carries a new positive handling fee of USD 0.35. Show Id, Amount, the reversal without the fee and the resulting signed balance with the fee.

**Expected output** · Id → Amount → Value 3 → Value 4

### Q007 — Reserve journal · On Hand Reserve journal

**Difficulty** · Intermediate

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A ledger holds current stock and a separate reserve equal to the threshold. Show Id, total planned units and the signed removal of both allocations.

**Expected output** · Id → Value 2 → Value 3

### Q008 — Shift correction · Employee ID Shift correction

**Difficulty** · Intermediate

**Source** · `hr.Attendance` · `EmployeeId int` · `WorkDate date` · `MinutesWorked int`

**Problem** · Write a query. A work log records minutes plus 15 minutes of preparation. Return employee, date, the adjusted total and a signed cancellation of recorded minutes alone.

**Expected output** · EmployeeId → WorkDate → Value 3 → Value 4

## Advanced

### Q009 — Matched launch fund · Budget Matched launch fund

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. The sponsor matches the budget twice and provides one additional USD 20 credit. Show Id, total funding including the original budget, then the negative sponsor contribution.

**Expected output** · Id → Value 2 → Value 3

### Q010 — Stipend recovery · Annual USD Stipend recovery

**Difficulty** · Advanced

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. A fixed USD 600 allowance is included before a five percent adjustment. Return Id, adjusted pay and the reversal of only the increased allowance.

**Expected output** · Id → Value 2 → Value 3

### Q011 — Deposit reversal · Total Deposit reversal

**Difficulty** · Advanced

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. A flat USD 5 fee is outside the 20 percent deposit. Deliver order Id, total upfront charge and a signed reversal covering only the deposit.

**Expected output** · Id → Value 2 → Value 3

### Q012 — Return bonus · Credit Return bonus

**Difficulty** · Advanced

**Source** · `sales.ReturnItems` · `Id int` · `Credit decimal(19,2)`

**Problem** · Write a query. A credit match pays an additional 10 percent of recorded credit plus a fixed USD 2. Report Id, the original credit, the combined value and a negative posting to undo the bonus only.

**Expected output** · Id → Credit → Value 3 → Value 4

## Edge

### Q013 — Unknown ceilings · Credit Limit Unknown ceilings

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. For every profile return Id, CreditLimit, a hypothetical USD 25 extension and its reversal including the original limit. A missing limit must leave both derived amounts unknown.

**Expected output** · Id → CreditLimit → Value 3 → Value 4

### Q014 — One-cent offset · Payment ID One-cent offset

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `PaymentId int` · `Amount decimal(19,2)`

**Problem** · Write a query. Show PaymentId, Amount, the signed balance after a positive one-cent adjustment and its opposite. Keep any exact zero.

**Expected output** · PaymentId → Amount → Value 3 → Value 4

### Q015 — Signed pack sizes · Qty Delta Signed pack sizes

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. Each movement unit represents five pieces. One additional loose piece is received on each posting. Return Id, the adjusted signed piece count and its balancing entry. Retain outbound movements.

**Expected output** · Id → Value 2 → Value 3

### Q016 — Free plan cancellation · Monthly Fee Free plan cancellation

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. Reverse a full year of plan charges, retaining a single positive USD 1 support fee. Return Id, the reversal before the fee and the final signed balance, including zero-fee plans.

**Expected output** · Id → Value 2 → Value 3
