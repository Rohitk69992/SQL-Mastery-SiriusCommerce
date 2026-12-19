# 06 · Mixed review

**Assessment** · A-9f2eb17af8011e

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

## Basic

### A-9f2eb17af8011e-B01 · Basic

**Task** Find the table for a dated local conversion rate. Give its two-part name and the business unit represented by one row.

### A-9f2eb17af8011e-B02 · Basic

**Task** A file is labeled Reviews, but its description says “a product listing”. Check the description against the dictionary and identify the correct qualified source for that description among Reviews and Products.

### A-9f2eb17af8011e-B03 · Basic

**Task** In this case, one carrier collects three parcels. Distinguish what the Shipments and Providers registers would represent. Supply the owning schema of each.

### A-9f2eb17af8011e-B04 · Basic

**Task** An inventory assigns Subscriptions to dbo and describes each row as an available service offer. Correct both parts of the inventory using the dictionary.

### A-9f2eb17af8011e-B05 · Basic

**Task** Choose between OrderItems and Returns for a record of a frozen checkout line. State the correct qualified name and why the other grain would mislead.

### A-9f2eb17af8011e-B06 · Basic

**Task** An export of Preferences is described as one row for a registered buyer. Identify the schema and explain the mismatch with the intended export unit.

### A-9f2eb17af8011e-B07 · Basic

**Task** The catalog team wants separate sections for a dated compensation rate and a sampled shift. Match SalaryHistory and Attendance to these units using their registered namespaces.

### A-9f2eb17af8011e-B08 · Basic

**Task** In this case, one purchase contains several incoming SKUs. The file should retain a procurement header as its unit. Choose the appropriate source from PurchaseOrders and PurchaseOrderItems, and record its namespace.

### A-9f2eb17af8011e-B09 · Basic

**Task** The source path for Interactions has lost its schema. Restore it and assess this interpretation of the resulting rows — several clicks are interpreted as several campaigns.

### A-9f2eb17af8011e-B10 · Basic

**Task** In a handover, old memberships are labeled as additional current buyers. Identify which distinction between SegmentHistory and Segments the handover loses. Give their fully schema-qualified names.

## Intermediate

### A-9f2eb17af8011e-I01 · Intermediate

**Task** Find the table for a recorded status transition. Give its two-part name and the business unit represented by one row.

### A-9f2eb17af8011e-I02 · Intermediate

**Task** A file is labeled ReturnItems, but its description says “a tender credit”. Check the description against the dictionary and identify the correct qualified source for that description among ReturnItems and Refunds.

### A-9f2eb17af8011e-I03 · Intermediate

**Task** In this case, one supplier is approved for three products. Distinguish what the SupplierProducts and Suppliers registers would represent. Supply the owning schema of each.

### A-9f2eb17af8011e-I04 · Intermediate

**Task** An inventory assigns Movements to dbo and describes each row as a current site and SKU balance. Correct both parts of the inventory using the dictionary.

### A-9f2eb17af8011e-I05 · Intermediate

**Task** Choose between Payments and PaymentTransactions for a record of a tender attempt. State the correct qualified name and why the other grain would mislead.

### A-9f2eb17af8011e-I06 · Intermediate

**Task** An export of Inventory is described as one row for a fulfillment site. Identify the schema and explain the mismatch with the intended export unit.

### A-9f2eb17af8011e-I07 · Intermediate

**Task** The catalog team wants separate sections for a customer's subscription agreement and a lifecycle change within an agreement. Match Subscriptions and SubscriptionHistory to these units using their registered namespaces.

### A-9f2eb17af8011e-I08 · Intermediate

**Task** In this case, an agent manages several open issues. The file should retain a customer issue as its unit. Choose the appropriate source from Tickets and Employees, and record its namespace.

### A-9f2eb17af8011e-I09 · Intermediate

**Task** The source path for PriceHistory has lost its schema. Restore it and assess this interpretation of the resulting rows — each new price is called a new SKU.

### A-9f2eb17af8011e-I10 · Intermediate

**Task** In a handover, a code that was never redeemed is treated as nonexistent. Identify which distinction between Redemptions and Coupons the handover loses. Give their fully schema-qualified names.

## Advanced

### A-9f2eb17af8011e-A01 · Advanced

**Task** Find the table for a sampled workday. Give its two-part name and the business unit represented by one row.

### A-9f2eb17af8011e-A02 · Advanced

**Task** A file is labeled AppEvents, but its description says “a customer lifecycle observation”. Check the description against the dictionary and identify the correct qualified source for that description among AppEvents and CustomerEvents.

### A-9f2eb17af8011e-A03 · Advanced

**Task** In this case, one SKU has both a color and a finish. Distinguish what the AttributeValues and Attributes registers would represent. Supply the owning schema of each.

### A-9f2eb17af8011e-A04 · Advanced

**Task** An inventory assigns ShipmentItems to dbo and describes each row as a parcel header. Correct both parts of the inventory using the dictionary.

### A-9f2eb17af8011e-A05 · Advanced

**Task** Choose between LoyaltyTransactions and LoyaltyAccounts for a record of a reward posting for an order. State the correct qualified name and why the other grain would mislead.

### A-9f2eb17af8011e-A06 · Advanced

**Task** An export of TrackingEvents is described as one row for a delivery company. Identify the schema and explain the mismatch with the intended export unit.

### A-9f2eb17af8011e-A07 · Advanced

**Task** The catalog team wants separate sections for a negative financial credit and a merchandise return approval. Match Refunds and Returns to these units using their registered namespaces.

### A-9f2eb17af8011e-A08 · Advanced

**Task** In this case, one file carries two identical source entries. The file should retain a received source occurrence as its unit. Choose the appropriate source from RawRecords and Batches, and record its namespace.

### A-9f2eb17af8011e-A09 · Advanced

**Task** The source path for FraudAlerts has lost its schema. Restore it and assess this interpretation of the resulting rows — a high score is counted as a confirmed loss.

### A-9f2eb17af8011e-A10 · Advanced

**Task** In a handover, each unsold model is dropped from the brand register. Identify which distinction between Products and Brands the handover loses. Give their fully schema-qualified names.

## Edge cases and logical traps

### A-9f2eb17af8011e-E01 · Edge cases and logical traps

**Task** Find the table for a saved basket. Give its two-part name and the business unit represented by one row.

### A-9f2eb17af8011e-E02 · Edge cases and logical traps

**Task** A file is labeled Invoices, but its description says “an allocation of tender”. Check the description against the dictionary and identify the correct qualified source for that description among Invoices and Payments.

### A-9f2eb17af8011e-E03 · Edge cases and logical traps

**Task** In this case, one root has child categories but no direct products. Distinguish what the Categories and Products registers would represent. Supply the owning schema of each.

### A-9f2eb17af8011e-E04 · Edge cases and logical traps

**Task** An inventory assigns Employees to dbo and describes each row as a rate change record. Correct both parts of the inventory using the dictionary.

### A-9f2eb17af8011e-E05 · Edge cases and logical traps

**Task** Choose between Orders and OrderItems for a record of a checkout commitment. State the correct qualified name and why the other grain would mislead.

### A-9f2eb17af8011e-E06 · Edge cases and logical traps

**Task** An export of Addresses is described as one row for a service location. Identify the schema and explain the mismatch with the intended export unit.

### A-9f2eb17af8011e-E07 · Edge cases and logical traps

**Task** The catalog team wants separate sections for a sellable SKU and a model shared by variants. Match Variants and Products to these units using their registered namespaces.

### A-9f2eb17af8011e-E08 · Edge cases and logical traps

**Task** In this case, a team hires two people on one day. The file should retain a staff member as its unit. Choose the appropriate source from Employees and Departments, and record its namespace.

### A-9f2eb17af8011e-E09 · Edge cases and logical traps

**Task** The source path for Messages has lost its schema. Restore it and assess this interpretation of the resulting rows — two messages are interpreted as two distinct cases.

### A-9f2eb17af8011e-E10 · Edge cases and logical traps

**Task** In a handover, a three-unit line is treated as three baskets. Identify which distinction between CartItems and Carts the handover loses. Give their fully schema-qualified names.
