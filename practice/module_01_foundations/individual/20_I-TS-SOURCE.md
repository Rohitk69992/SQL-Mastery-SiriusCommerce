# 20 · FROM

**Assessment** · I-TS-SOURCE

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

**Contract** · Write a query returning every stored field in catalog order for each source row. Use one source per result. Where two registers are offered, choose the one matching the required grain. Include the requested observation alongside the grid.

## Basic

### I-TS-SOURCE-B01 · Basic

**Task** Provide the hr.Departments directory for a staffing review. Identify the field that distinguishes departments with similar descriptions.

### I-TS-SOURCE-B02 · Basic

**Task** For sales.Plans, include free offers in the rate sheet. Report which column carries the recurring charge.

### I-TS-SOURCE-B03 · Basic

**Task** Retrieve finance.Currencies for a selector. State whether each row represents a currency or a dated quote.

### I-TS-SOURCE-B04 · Basic

**Task** For logistics.Providers, supply the carrier directory. Identify the difference between a carrier and a package in the result.

## Intermediate

### I-TS-SOURCE-I01 · Intermediate

**Task** A buyer wants one record per brand, including brands without a product sale. Decide between catalog.Brands and catalog.Products. Explain why a model-level extract would change the count.

### I-TS-SOURCE-I02 · Intermediate

**Task** The marketing team needs segment definitions, including those with no recorded assignment. Choose core.Segments or core.SegmentHistory. Identify the attribute an assignment would need that a definition does not.

### I-TS-SOURCE-I03 · Intermediate

**Task** A payment configuration screen needs supported methods independent of successful or failed attempts. Choose finance.Payments or finance.PaymentMethods and state which transaction details the resulting file can establish.

### I-TS-SOURCE-I04 · Intermediate

**Task** A taxonomy export must include root nodes. Supply catalog.Categories and identify which missing reference can indicate a root. Explain whether a missing parent value means a missing row.

## Advanced

### I-TS-SOURCE-A01 · Advanced

**Task** A capacity planner wants one entry per storage site, including a site with no current balance. Decide between inventory.Inventory and inventory.Warehouses. State which level could repeat the same site and why.

### I-TS-SOURCE-A02 · Advanced

**Task** An internationalization test needs cities and time-zone names but must exclude customers’ street addresses. Choose core.Addresses or core.Markets. Verify both the requested coverage and the privacy constraint against the resulting headings.

### I-TS-SOURCE-A03 · Advanced

**Task** A design tool needs the definitions of configurable properties without any SKU-specific values. Choose catalog.Attributes or catalog.AttributeValues. State whether two SKUs sharing an option would require two rows in the requested file.

### I-TS-SOURCE-A04 · Advanced

**Task** A compliance reviewer wants one archive entry per imported file, including a hypothetical file with no accepted records. Pick staging.Batches or staging.RawRecords. State whether a rejected line would need its own entry and identify which source could expose raw inputs.

## Edge cases and logical traps

### I-TS-SOURCE-E01 · Edge cases and logical traps

**Task** Two identical input lines must still occupy two rows. Retrieve staging.RawRecords without cleaning malformed fields. Identify the evidence that separates a repeated external code from a repeated source occurrence.

### I-TS-SOURCE-E02 · Edge cases and logical traps

**Task** Read sandbox.Notes without adding a test row. Record the actual grid dimensions and explain which part of the result would remain observable if the table were empty.

### I-TS-SOURCE-E03 · Edge cases and logical traps

**Task** A conversion audit must retain historical quotations even when a currency repeats. Choose finance.Currencies or finance.ExchangeRates. Identify the fields that distinguish a later quote from a new currency.

### I-TS-SOURCE-E04 · Edge cases and logical traps

**Task** The inventory of issued voucher definitions must include unused codes. Decide between marketing.Coupons and marketing.Redemptions. State why a repeated campaign or a zero redemption count cannot establish that a code is missing.
