# Addition

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Stock coverage · On Hand adjustment

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A reserve ledger treats current stock and threshold units as separate planned allocations. Return Id, OnHand, ReorderPoint, followed by their combined unit requirement.

**Expected output** · Id → OnHand → ReorderPoint → their combined unit requirement

### Q002 — Basket contents · Qty adjustment

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Each basket line earns a single bonus unit. Return Id, Qty, followed by the promised quantity.

**Expected output** · Id → Qty → promised quantity

### Q003 — Tender attempts · Amount adjustment

**Difficulty** · Basic

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A statement compares the tender to its value after a fixed USD 0.75 addition. Return Id, Amount, followed by the adjusted amount.

**Expected output** · Id → Amount → adjusted amount

### Q004 — Customer profiles · Full Name adjustment

**Difficulty** · Basic

**Source** · `core.Customers` · `Id int` · `FullName nvarchar(100)`

**Problem** · Write a query. Print registered names followed directly by an exclamation mark. Return Id, FullName, followed by the greeting label.

**Expected output** · Id → FullName → greeting label

### Q005 — Product range · Label adjustment

**Difficulty** · Basic

**Source** · `catalog.Products` · `Id int` · `Label nvarchar(120)`

**Problem** · Write a query. Assemble a public label beginning with the text Model and one space. Return Id, Label, followed by the product label.

**Expected output** · Id → Label → product label

## Intermediate

### Q006 — Market coverage · Country adjustment

**Difficulty** · Intermediate

**Source** · `core.Markets` · `Id int` · `Country nvarchar(40)` · `City nvarchar(60)`

**Problem** · Write a query. Format a location with city first, a comma and one space, then country. Return Id, City, Country, followed by the location text.

**Expected output** · Id → City → Country → location text

### Q007 — Sourcing directory · Lead Days adjustment

**Difficulty** · Intermediate

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. A lead allowance includes three shipping days and two receiving days. Return Id, LeadDays, followed by the allowance in days.

**Expected output** · Id → LeadDays → allowance in days

### Q008 — Checkout audit · Total adjustment

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. The reference quote includes an extra USD 0.25 insurance and USD 1.10 packing. Return Id, Total, followed by the total quote.

**Expected output** · Id → Total → total quote

### Q009 — Voucher terms · Code adjustment

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `Code nvarchar(24)`

**Problem** · Write a query. Mark the stored code with surrounding square brackets. Return Id, Code, followed by the display token.

**Expected output** · Id → Code → display token

### Q010 — Address register · Street adjustment

**Difficulty** · Intermediate

**Source** · `core.Addresses` · `Id int` · `Street nvarchar(150)` · `PostalCode nvarchar(15) NULL`

**Problem** · Write a query. Append a hyphen and the stored postal code to the street with no other separator. Leave absent-code combinations missing. Return Id, Street, PostalCode, followed by the mailing reference.

**Expected output** · Id → Street → PostalCode → mailing reference

## Advanced

### Q011 — Currencies · Code adjustment

**Difficulty** · Advanced

**Source** · `finance.Currencies` · `Id int` · `Code nvarchar(3)` · `Label nvarchar(40)`

**Problem** · Write a query. Prepare a currency title consisting of label, space and code inside parentheses. Return Id, Label, Code, followed by the title.

**Expected output** · Id → Label → Code → title

### Q012 — Service queue · Subject adjustment

**Difficulty** · Advanced

**Source** · `support.Tickets` · `Id int` · `Subject nvarchar(90)`

**Problem** · Write a query. Produce a subject prefixed by the exact text Agent's file and a colon followed by one space. Return Id, Subject, followed by the caption.

**Expected output** · Id → Subject → caption

### Q013 — Brands · Label adjustment

**Difficulty** · Advanced

**Source** · `catalog.Brands` · `Id int` · `Label nvarchar(50)`

**Problem** · Write a query. Attach a leading Unicode star, one space and a trailing registered symbol to the stored label. Return Id, Label, followed by the display brand.

**Expected output** · Id → Label → display brand

### Q014 — Stock coverage · On Hand adjustment

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A shipment adds half a unit to a trial allocation formed from both recorded quantities. Return Id, OnHand, ReorderPoint, followed by the fractional allocation.

**Expected output** · Id → OnHand → ReorderPoint → fractional allocation

### Q015 — Line pricing · Unit Price adjustment

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. A simulated surcharge equals one unit price plus the entire line discount. Keep the original line figures separate. Return Id, UnitPrice, Discount, followed by the surcharge.

**Expected output** · Id → UnitPrice → Discount → surcharge

## Edge

### Q016 — Customer profiles · Full Name adjustment

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `FullName nvarchar(100)` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. Display the registered name followed by a space and the nickname in parentheses. Preserve missing nicknames as missing combined labels. Return Id, FullName, Nickname, followed by the combined name.

**Expected output** · Id → FullName → Nickname → combined name

### Q017 — Import audit · Raw Date adjustment

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int` · `RawDate nvarchar(40) NULL` · `RawAmount nvarchar(40) NULL`

**Problem** · Write a query. Make an audit token from the raw amount, a slash and the raw date, with no conversions or substitutions. Return Id, RawAmount, RawDate, followed by the token as text.

**Expected output** · Id → RawAmount → RawDate → token as text

### Q018 — Refunds · Amount adjustment

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Apply a one-cent positive correction to each recorded signed credit, preserving a possible result of zero. Return Id, Amount, followed by the corrected signed amount.

**Expected output** · Id → Amount → corrected signed amount

### Q019 — Feedback · Body adjustment

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Reviews` · `Id int` · `Body nvarchar(500) NULL`

**Problem** · Write a query. Wrap each review body in quotation marks. Retain a missing body as a missing result. Return Id, Body, followed by the quoted text.

**Expected output** · Id → Body → quoted text

### Q020 — Customer profiles · Nickname adjustment

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. Append the two visible digits 01 to each nickname without trimming, including empty and whitespace-only inputs. Leave missing names missing. Return Id, Nickname, followed by the resulting text.

**Expected output** · Id → Nickname → resulting text
