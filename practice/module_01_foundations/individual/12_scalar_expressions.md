# Scalar expressions

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Checkout audit preview

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. A checkout screen needs both an original and a working copy of the amount. Return Id, Total, followed by a second copy of the checkout total.

**Expected output** · Id → Total → Total

### Q002 — Stock coverage preview

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Set up a two-cell holding and threshold comparison panel. Return Id, OnHand, ReorderPoint, followed by a duplicate of the units on hand, then a duplicate of the threshold.

**Expected output** · Id → OnHand → ReorderPoint → OnHand → ReorderPoint

### Q003 — Staff register preview

**Difficulty** · Basic

**Source** · `hr.Employees` · `Id int`

**Problem** · Write a query. A payroll layout starts everyone with an empty text annotation. Return Id, followed by a zero-character text field.

**Expected output** · Id → a zero-character text field

### Q004 — Customer profiles preview

**Difficulty** · Basic

**Source** · `core.Customers` · `Id int` · `FullName nvarchar(100)`

**Problem** · Write a query. A mailing form repeats the registered name as the initial recipient. Return Id, FullName, followed by the same name in the recipient position.

**Expected output** · Id → FullName → FullName

## Intermediate

### Q005 — Parcel handoff preview

**Difficulty** · Intermediate

**Source** · `logistics.Shipments` · `Id int` · `PromisedAt datetime2(0)`

**Problem** · Write a query. A parcel template opens with a deadline and an identical trial deadline. Return Id, PromisedAt, followed by the original promise again, then the text UTC.

**Expected output** · Id → PromisedAt → PromisedAt → Value 4

### Q006 — Product range preview

**Difficulty** · Intermediate

**Source** · `catalog.Products` · `Id int` · `ReleasedOn date`

**Problem** · Write a query. A release card needs an unchanged calendar value and an unassigned editor. Return Id, ReleasedOn, followed by the release date again, then empty text.

**Expected output** · Id → ReleasedOn → ReleasedOn → Value 4

### Q007 — Tender attempts preview

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)` · `Status nvarchar(16)`

**Problem** · Write a query. A tender appears on both sides of a printed receipt. Return Id, Amount, Status, followed by a repeated amount, then a repeated decision.

**Expected output** · Id → Amount → Status → Amount → Status

### Q008 — Voucher terms preview

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. A marketing form has separate slots for a number and a printed symbol. Return Id, PercentOff, followed by a second copy of the recorded discount percentage, then the percent character as text.

**Expected output** · Id → PercentOff → PercentOff → Value 4

## Advanced

### Q009 — Market coverage preview

**Difficulty** · Advanced

**Source** · `core.Markets` · `Id int` · `City nvarchar(60)`

**Problem** · Write a query. Keep a city as a visible field and a second localized display candidate. Return Id, City, followed by the same city again, then the fixed Unicode text 東京.

**Expected output** · Id → City → City → Value 4

### Q010 — Shift records preview

**Difficulty** · Advanced

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. Distinguish the recorded duration from the printed default. Return Id, MinutesWorked, followed by a duplicate duration, then the three-character text 000, then a numeric zero.

**Expected output** · Id → MinutesWorked → MinutesWorked → Value 4 → Value 5

### Q011 — Service transcript preview

**Difficulty** · Advanced

**Source** · `support.Messages` · `Id int` · `FromAgent bit`

**Problem** · Write a query. Prepare a paired language card for each sender flag. Return Id, FromAgent, followed by the original flag again, then the text Agent, then the text 担当者.

**Expected output** · Id → FromAgent → FromAgent → Value 4 → Value 5

### Q012 — Address register preview

**Difficulty** · Advanced

**Source** · `core.Addresses` · `Id int` · `PostalCode nvarchar(15) NULL`

**Problem** · Write a query. The postal proof must preserve missing codes alongside a separate printable fallback. Return Id, PostalCode, followed by the unchanged code again, then the fixed text Unknown.

**Expected output** · Id → PostalCode → PostalCode → Value 4

## Edge

### Q013 — Customer profiles preview

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. Show the distinctions a nickname import must preserve. Return Id, Nickname, followed by the nickname again without cleaning, then empty text, then one ordinary space.

**Expected output** · Id → Nickname → Nickname → Value 4 → Value 5

### Q014 — Application telemetry preview

**Difficulty** · Edge cases and logical traps

**Source** · `analytics.AppEvents` · `Id int` · `OccurredAt datetimeoffset(3)`

**Problem** · Write a query. The telemetry proof must preserve offsets and fractional instants in its second display position. Return Id, OccurredAt, followed by the exact same timestamp including its offset.

**Expected output** · Id → OccurredAt → OccurredAt

### Q015 — Service queue preview

**Difficulty** · Edge cases and logical traps

**Source** · `support.Tickets` · `Id int` · `ClosedAt datetime2(0) NULL`

**Problem** · Write a query. A service template must distinguish a missing closing time from a text caption. Return Id, ClosedAt, followed by the untouched closing value again, then the literal text “Open?”.

**Expected output** · Id → ClosedAt → ClosedAt → Value 4

### Q016 — Category tree preview

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Categories` · `Id int` · `ParentId int NULL`

**Problem** · Write a query. Preserve each root’s missing parent reference in both roles. Return Id, ParentId, followed by another unmodified copy of the parent reference, then the fixed text Parent.

**Expected output** · Id → ParentId → ParentId → Value 4
