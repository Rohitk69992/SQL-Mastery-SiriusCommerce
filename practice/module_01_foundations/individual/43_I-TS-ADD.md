# 43 · Addition

**Assessment** · I-TS-ADD

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-ADD-B01 · Basic

**Task** A reserve ledger treats current stock and threshold units as separate planned allocations. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by their combined unit requirement.

### I-TS-ADD-B02 · Basic

**Task** Each basket line earns a single bonus unit. Use sales.CartItems. Return Id, Qty, followed by the promised quantity.

### I-TS-ADD-B03 · Basic

**Task** A statement compares the tender to its value after a fixed USD 0.75 addition. Use finance.Payments. Return Id, Amount, followed by the adjusted amount.

### I-TS-ADD-B04 · Basic

**Task** Print registered names followed directly by an exclamation mark. Use core.Customers. Return Id, FullName, followed by the greeting label.

### I-TS-ADD-B05 · Basic

**Task** Assemble a public label beginning with the text Model and one space. Use catalog.Products. Return Id, Label, followed by the product label.

## Intermediate

### I-TS-ADD-I01 · Intermediate

**Task** Format a location with city first, a comma and one space, then country. Use core.Markets. Return Id, City, Country, followed by the location text.

### I-TS-ADD-I02 · Intermediate

**Task** A lead allowance includes three shipping days and two receiving days. Use inventory.Suppliers. Return Id, LeadDays, followed by the allowance in days.

### I-TS-ADD-I03 · Intermediate

**Task** The reference quote includes an extra USD 0.25 insurance and USD 1.10 packing. Use sales.Orders. Return Id, Total, followed by the total quote.

### I-TS-ADD-I04 · Intermediate

**Task** Mark the stored code with surrounding square brackets. Use marketing.Coupons. Return Id, Code, followed by the display token.

### I-TS-ADD-I05 · Intermediate

**Task** Append a hyphen and the stored postal code to the street with no other separator. Leave absent-code combinations missing. Use core.Addresses. Return Id, Street, PostalCode, followed by the mailing reference.

## Advanced

### I-TS-ADD-A01 · Advanced

**Task** Prepare a currency title consisting of label, space and code inside parentheses. Use finance.Currencies. Return Id, Label, Code, followed by the title.

### I-TS-ADD-A02 · Advanced

**Task** Produce a subject prefixed by the exact text Agent's file and a colon followed by one space. Use support.Tickets. Return Id, Subject, followed by the caption.

### I-TS-ADD-A03 · Advanced

**Task** Attach a leading Unicode star, one space and a trailing registered symbol to the stored label. Use catalog.Brands. Return Id, Label, followed by the display brand.

### I-TS-ADD-A04 · Advanced

**Task** A shipment adds half a unit to a trial allocation formed from both recorded quantities. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by the fractional allocation.

### I-TS-ADD-A05 · Advanced

**Task** A simulated surcharge equals one unit price plus the entire line discount. Keep the original line figures separate. Use sales.OrderItems. Return Id, UnitPrice, Discount, followed by the surcharge.

## Edge cases and logical traps

### I-TS-ADD-E01 · Edge cases and logical traps

**Task** Display the registered name followed by a space and the nickname in parentheses. Preserve missing nicknames as missing combined labels. Use core.Customers. Return Id, FullName, Nickname, followed by the combined name.

### I-TS-ADD-E02 · Edge cases and logical traps

**Task** Make an audit token from the raw amount, a slash and the raw date, with no conversions or substitutions. Use staging.RawRecords. Return Id, RawAmount, RawDate, followed by the token as text.

### I-TS-ADD-E03 · Edge cases and logical traps

**Task** Apply a one-cent positive correction to each recorded signed credit, preserving a possible result of zero. Use finance.Refunds. Return Id, Amount, followed by the corrected signed amount.

### I-TS-ADD-E04 · Edge cases and logical traps

**Task** Wrap each review body in quotation marks. Retain a missing body as a missing result. Use catalog.Reviews. Return Id, Body, followed by the quoted text.

### I-TS-ADD-E05 · Edge cases and logical traps

**Task** Append the two visible digits 01 to each nickname without trimming, including empty and whitespace-only inputs. Leave missing names missing. Use core.Customers. Return Id, Nickname, followed by the resulting text.
