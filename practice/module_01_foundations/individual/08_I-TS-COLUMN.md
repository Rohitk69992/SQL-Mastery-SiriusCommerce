# 08 · Columns and domains

**Assessment** · I-TS-COLUMN

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

## Basic

### I-TS-COLUMN-B01 · Basic

**Task** Inspect core.Customers and identify which field records birth as a calendar date without a time of day.

### I-TS-COLUMN-B02 · Basic

**Task** Report the declared capacity and character type of the SKU field in catalog.Variants.

### I-TS-COLUMN-B03 · Basic

**Task** Determine the storage domain for the number of units on a sales.OrderItems line.

### I-TS-COLUMN-B04 · Basic

**Task** Identify both communication flags in core.Preferences and report their common data type.

### I-TS-COLUMN-B05 · Basic

**Task** Read the declared type of the order total. State the precision and the scale separately.

## Intermediate

### I-TS-COLUMN-I01 · Intermediate

**Task** Which stored attributes distinguish an order being placed from a shipment actually arriving? Compare their nullability.

### I-TS-COLUMN-I02 · Intermediate

**Task** Compare AnnualUSD in hr.SalaryHistory with UnitsPerUSD in finance.ExchangeRates. Which preserves finer fractional increments?

### I-TS-COLUMN-I03 · Intermediate

**Task** An import sends a blank nickname. Determine whether the nickname definition allows an absent value as well as text.

### I-TS-COLUMN-I04 · Intermediate

**Task** Which fields in support.Tickets allow an absent reference to an agent or an order? Report the declared type of each.

### I-TS-COLUMN-I05 · Intermediate

**Task** Contrast analytics.AppEvents.OccurredAt with sales.Orders.OrderedAt for offset storage and fractional time precision.

## Advanced

### I-TS-COLUMN-A01 · Advanced

**Task** A file defines every price as whole dollars. Identify the detail lost relative to the catalog price column and a valid example of that loss.

### I-TS-COLUMN-A02 · Advanced

**Task** A buyer reference is printed with leading zeros. Compare the domains of CustomerId in sales.Orders and RawCustomer in staging.RawRecords for preserving that representation.

### I-TS-COLUMN-A03 · Advanced

**Task** Inspect the declared text capacity of a review and a support message. Decide whether every maximum-length ASCII review could fit unchanged in a message.

### I-TS-COLUMN-A04 · Advanced

**Task** Identify the maximum number of integer digits available to an exchange rate and explain how its scale affects the limit.

### I-TS-COLUMN-A05 · Advanced

**Task** A timestamp import needs to retain the original offset. Decide which event time domain in analytics can do so and which audit timestamp cannot.

## Edge cases and logical traps

### I-TS-COLUMN-E01 · Edge cases and logical traps

**Task** A nickname consists only of spaces. State whether column nullability alone would distinguish this from an empty string.

### I-TS-COLUMN-E02 · Edge cases and logical traps

**Task** A customer has a recorded credit limit of zero. Explain why a missing limit conveys a different fact even though both may display as blank in a report.

### I-TS-COLUMN-E03 · Edge cases and logical traps

**Task** A monetary input has three meaningful digits after the decimal point. Can the order total retain it exactly if its final digit is nonzero?

### I-TS-COLUMN-E04 · Edge cases and logical traps

**Task** Audit detail and application payload both look like text when copied. Identify their actual declared storage types and which one is native markup.

### I-TS-COLUMN-E05 · Edge cases and logical traps

**Task** A delivery time is absent. Determine whether the shipment definition permits the absence and whether that fact alone proves a delivery was late.
