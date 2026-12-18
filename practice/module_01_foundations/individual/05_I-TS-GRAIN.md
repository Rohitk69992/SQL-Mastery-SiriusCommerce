# 05 · Rows and table grain

**Assessment** · I-TS-GRAIN

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

## Basic

### I-TS-GRAIN-B01 · Basic

**Task** Describe the business unit represented by a single record in sales.Orders.

### I-TS-GRAIN-B02 · Basic

**Task** A checkout has three different merchandise lines. Which table represents each merchandise line individually?

### I-TS-GRAIN-B03 · Basic

**Task** In core.Customers, does one record describe a customer, an address or a purchase? Cite the catalog description.

### I-TS-GRAIN-B04 · Basic

**Task** Decide whether a record in hr.Departments represents an organizational unit or an individual worker.

### I-TS-GRAIN-B05 · Basic

**Task** Name the real-world object represented by one record in logistics.Providers, distinct from one parcel.

## Intermediate

### I-TS-GRAIN-I01 · Intermediate

**Task** A basket contains four units of one variant on a single line. How many basket-line records does that statement describe?

### I-TS-GRAIN-I02 · Intermediate

**Task** A customer saves home and office delivery destinations. What population would a list of address records represent?

### I-TS-GRAIN-I03 · Intermediate

**Task** A staff member's pay is revised twice after the starting rate. How many compensation versions are described if all three are retained?

### I-TS-GRAIN-I04 · Intermediate

**Task** Different products belong to one category. Identify which record type would preserve the category as a single business unit.

### I-TS-GRAIN-I05 · Intermediate

**Task** A monitoring file contains several application events for one person. Explain why its record count cannot stand in for a headcount.

## Advanced

### I-TS-GRAIN-A01 · Advanced

**Task** A finance analyst labels every processor event as a payment. Contrast the units recorded by finance.Payments and finance.PaymentTransactions.

### I-TS-GRAIN-A02 · Advanced

**Task** A manager counts support conversations by counting message records. Describe the bias when one case has several replies.

### I-TS-GRAIN-A03 · Advanced

**Task** A supplier quotes several products and a product has several suppliers. State the unit of a sourcing terms record.

### I-TS-GRAIN-A04 · Advanced

**Task** A product has two color options and each has a different SKU. Describe the catalog levels needed to distinguish models from sellable items.

### I-TS-GRAIN-A05 · Advanced

**Task** An operations dashboard confuses stock at a site with changes to stock. Identify the unit of observation for each kind of record.

## Edge cases and logical traps

### I-TS-GRAIN-E01 · Edge cases and logical traps

**Task** A customer without an order remains in the customer register. Which population is understated if order rows are treated as a census of buyers and nonbuyers?

### I-TS-GRAIN-E02 · Edge cases and logical traps

**Task** A fully shipped order has no explicit split allocations. Explain why an allocation row count need not equal parcel count under the documented model.

### I-TS-GRAIN-E03 · Edge cases and logical traps

**Task** Two records of the same status are recorded for one order at separate moments in a hypothetical history. What would be lost if the unit were changed to one record per order?

### I-TS-GRAIN-E04 · Edge cases and logical traps

**Task** The case archive is sampled. Does an absent message record establish that no conversation took place? State the defensible interpretation.

### I-TS-GRAIN-E05 · Edge cases and logical traps

**Task** A batch contains duplicate source records. Differentiate one imported occurrence from one confirmed business transaction.
