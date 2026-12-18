# 40 · Scalar expressions

**Assessment** · I-TS-EXPR

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-EXPR-B01 · Basic

**Task** A checkout screen needs both an original and a working copy of the amount. Use sales.Orders. Return Id, Total, followed by a second copy of the checkout total. Which requested value positions can vary with the record?

### I-TS-EXPR-B02 · Basic

**Task** The inspection card pairs the recorded rating with its maximum possible scale. Use catalog.Reviews. Return Id, Rating, followed by the unchanged rating again, then the numerical ceiling of five. State the declared type of the first returned field separately.

### I-TS-EXPR-B03 · Basic

**Task** Set up a two-cell holding and threshold comparison panel. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by a duplicate of the units on hand, then a duplicate of the threshold. How many data cells does one source record contribute?

### I-TS-EXPR-B04 · Basic

**Task** A payroll layout starts everyone with an empty text annotation. Use hr.Employees. Return Id, followed by a zero-character text field. Identify any position whose contents are fixed by the contract.

### I-TS-EXPR-B05 · Basic

**Task** Pricing needs the recorded charge repeated next to its denomination. Use sales.Plans. Return Id, MonthlyFee, followed by a second copy of the charge, then the text USD. Distinguish the stored positions from the additional display positions.

### I-TS-EXPR-B06 · Basic

**Task** A mailing form repeats the registered name as the initial recipient. Use core.Customers. Return Id, FullName, followed by the same name in the recipient position. Does repeating a value produce an extra source row? Answer separately.

## Intermediate

### I-TS-EXPR-I01 · Intermediate

**Task** A parcel template opens with a deadline and an identical trial deadline. Use logistics.Shipments. Return Id, PromisedAt, followed by the original promise again, then the text UTC. Which requested value positions can vary with the record? Identify which cell carries a time zone label and which ones carry instants.

### I-TS-EXPR-I02 · Intermediate

**Task** Preserve the recorded count and a separate baseline quantity. Use sales.CartItems. Return Id, Qty, followed by a repeated quantity, then a numerical one. State the declared type of the first returned field separately. Could the stored and default quantities disagree without either being missing? Explain.

### I-TS-EXPR-I03 · Intermediate

**Task** A release card needs an unchanged calendar value and an unassigned editor. Use catalog.Products. Return Id, ReleasedOn, followed by the release date again, then empty text. How many data cells does one source record contribute? Identify the declared type of the date and distinguish it from the annotation.

### I-TS-EXPR-I04 · Intermediate

**Task** A tender appears on both sides of a printed receipt. Use finance.Payments. Return Id, Amount, Status, followed by a repeated amount, then a repeated decision. Identify any position whose contents are fixed by the contract. If two attempts have the same amount, which fields are still evaluated for each attempt?

### I-TS-EXPR-I05 · Intermediate

**Task** Prepare a compensation import test with original and trial numeric precision. Use hr.SalaryHistory. Return Id, AnnualUSD, followed by the unchanged annual amount, then a numeric zero with two decimal places. Distinguish the stored positions from the additional display positions. Classify the default by its numeric scale and compare it with the pay rate.

### I-TS-EXPR-I06 · Intermediate

**Task** A marketing form has separate slots for a number and a printed symbol. Use marketing.Coupons. Return Id, PercentOff, followed by a second copy of the recorded discount percentage, then the percent character as text. Does repeating a value produce an extra source row? Answer separately. State whether a printed percent symbol changes the magnitude of the stored rate.

## Advanced

### I-TS-EXPR-A01 · Advanced

**Task** Keep a city as a visible field and a second localized display candidate. Use core.Markets. Return Id, City, followed by the same city again, then the fixed Unicode text 東京. Explain whether the copy retains the stored type. Which cells can vary if only the city changes? State whether the fixed text can preserve its script.

### I-TS-EXPR-A02 · Advanced

**Task** A translation form needs an unmodified monthly quotation and a unit-rate benchmark. Use finance.ExchangeRates. Return Id, UnitsPerUSD, followed by a repeated quotation, then the exact numeric value one at six decimal places. Identify any text-only positions among the added fields. Compare the scale of the marker with the declared rate and explain why displayed equality does not prove a shared source.

### I-TS-EXPR-A03 · Advanced

**Task** Distinguish the recorded duration from the printed default. Use hr.Attendance. Return Id, MinutesWorked, followed by a duplicate duration, then the three-character text 000, then a numeric zero. State which requested cells can be NULL. Which defaults could a numeric-only receiver misinterpret? Account for leading zeroes.

### I-TS-EXPR-A04 · Advanced

**Task** Prepare a paired language card for each sender flag. Use support.Messages. Return Id, FromAgent, followed by the original flag again, then the text Agent, then the text 担当者. Name the domain of the last added value. Explain whether the captions by themselves establish the actual sender role.

### I-TS-EXPR-A05 · Advanced

**Task** A reconciliation archive retains two distinguishable representations of a sample reference. Use finance.Invoices. Return Id, OrderId, followed by a second order reference, then the text 001, then the integer one. Would identical adjacent values reduce the width of the result? Identify the cells whose appearance might converge in a numeric-only export. Explain what information would disappear.

### I-TS-EXPR-A06 · Advanced

**Task** The postal proof must preserve missing codes alongside a separate printable fallback. Use core.Addresses. Return Id, PostalCode, followed by the unchanged code again, then the fixed text Unknown. Identify the additional values that must agree across every row. Explain whether a missing postal value can become the printed placeholder merely by displaying them together.

## Edge cases and logical traps

### I-TS-EXPR-E01 · Edge cases and logical traps

**Task** Show the distinctions a nickname import must preserve. Use core.Customers. Return Id, Nickname, followed by the nickname again without cleaning, then empty text, then one ordinary space. Explain whether the copy retains the stored type. Distinguish absent, empty and single-space cells even when the client renders them similarly.

### I-TS-EXPR-E02 · Edge cases and logical traps

**Task** Keep a verbatim source value next to an explicit status placeholder. Use staging.RawRecords. Return Id, RawAmount, followed by the same original amount text again, then the four letters NULL. Identify any text-only positions among the added fields. State which positions retain malformed text and which carry a literal marker.

### I-TS-EXPR-E03 · Edge cases and logical traps

**Task** The telemetry proof must preserve offsets and fractional instants in its second display position. Use analytics.AppEvents. Return Id, OccurredAt, followed by the exact same timestamp including its offset. State which requested cells can be NULL. Report whether the copied instant preserves fractional seconds and the original offset.

### I-TS-EXPR-E04 · Edge cases and logical traps

**Task** A service template must distinguish a missing closing time from a text caption. Use support.Tickets. Return Id, ClosedAt, followed by the untouched closing value again, then the literal text “Open?”. Name the domain of the last added value. Explain why a caption alone cannot establish the ticket state.

### I-TS-EXPR-E05 · Edge cases and logical traps

**Task** An intake test distinguishes no recorded credit, stored zero and a fixed numerical default. Use core.Customers. Return Id, CreditLimit, followed by an unchanged second limit, then the fixed decimal zero at scale two. Would identical adjacent values reduce the width of the result? Explain why the printed zero cannot serve as evidence that a limit was assigned.

### I-TS-EXPR-E06 · Edge cases and logical traps

**Task** Preserve each root’s missing parent reference in both roles. Use catalog.Categories. Return Id, ParentId, followed by another unmodified copy of the parent reference, then the fixed text Parent. Identify the additional values that must agree across every row. State whether an unassigned parent can yield a populated second copy under this contract.
