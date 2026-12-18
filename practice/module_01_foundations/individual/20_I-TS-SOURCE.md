# 20 · FROM

**Assessment** · I-TS-SOURCE

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-SOURCE-B01 · Basic

**Task** The organization chart team needs the department directory, independent of staffing. Return the complete hr.Departments register, all stored fields in catalog order.

### I-TS-SOURCE-B02 · Basic

**Task** The subscription desk wants the available service offers, including free plans. Return the complete sales.Plans register, all stored fields in catalog order.

### I-TS-SOURCE-B03 · Basic

**Task** The reporting team needs denomination definitions without monthly quotations. Return the complete finance.Currencies register, all stored fields in catalog order.

### I-TS-SOURCE-B04 · Basic

**Task** Logistics wants one record per carrier rather than per parcel. Return the complete logistics.Providers register, all stored fields in catalog order.

## Intermediate

### I-TS-SOURCE-I01 · Intermediate

**Task** The catalog needs private labels regardless of how many models use them. Return the complete catalog.Brands register, all stored fields in catalog order.

### I-TS-SOURCE-I02 · Intermediate

**Task** Prepare the band dictionary independently of membership history. Return the complete core.Segments register, all stored fields in catalog order.

### I-TS-SOURCE-I03 · Intermediate

**Task** Supply the reference list of payment instruments without transaction records. Return the complete finance.PaymentMethods register, all stored fields in catalog order.

### I-TS-SOURCE-I04 · Intermediate

**Task** Preserve both root and nested families, even families with no products. Return the complete catalog.Categories register, all stored fields in catalog order.

## Advanced

### I-TS-SOURCE-A01 · Advanced

**Task** The facilities census includes planned sites without stock. Return the complete inventory.Warehouses register, all stored fields in catalog order.

### I-TS-SOURCE-A02 · Advanced

**Task** The geographic register needs its time zone and currency metadata intact. Return the complete core.Markets register, all stored fields in catalog order.

### I-TS-SOURCE-A03 · Advanced

**Task** The configuration team needs defined variant properties rather than option assignments. Return the complete catalog.Attributes register, all stored fields in catalog order.

### I-TS-SOURCE-A04 · Advanced

**Task** Compliance needs imported-file provenance without exposing the raw payload rows. Return the complete staging.Batches register, all stored fields in catalog order.

## Edge cases and logical traps

### I-TS-SOURCE-E01 · Edge cases and logical traps

**Task** Keep every malformed source occurrence and repeated external identifier exactly as received. Return the complete staging.RawRecords register, all stored fields in catalog order.

### I-TS-SOURCE-E02 · Edge cases and logical traps

**Task** Inspect the baseline scratchpad as it currently stands. Leave the contents unchanged. Return the complete sandbox.Notes register, all stored fields in catalog order.

### I-TS-SOURCE-E03 · Edge cases and logical traps

**Task** A handover needs the entire stored rate history. No most-recent-period assumption is allowed. Return the complete finance.ExchangeRates register, all stored fields in catalog order.

### I-TS-SOURCE-E04 · Edge cases and logical traps

**Task** Include future-valid discount codes even if no redemption is recorded. Return the complete marketing.Coupons register, all stored fields in catalog order.
