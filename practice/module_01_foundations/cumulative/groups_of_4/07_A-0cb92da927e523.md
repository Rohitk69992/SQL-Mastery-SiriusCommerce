# 07 · Mixed review

**Assessment** · A-0cb92da927e523

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

**Contract** · For each handoff, give the catalog finding and decide whether the evidence establishes the current read-only source. Keep evidence from a saved file separate from observations of the active session.

## Basic

### A-0cb92da927e523-B01 · Basic

**Task** Evidence supplied — a connected reference editor. Locate Reviews and label its record unit.

### A-0cb92da927e523-B02 · Basic

**Task** Evidence supplied — an offline screenshot of the catalog. Locate OrderItems and label its record unit.

### A-0cb92da927e523-B03 · Basic

**Task** Evidence supplied — a live editor targeting the writable copy. Locate PurchaseOrders and label its record unit.

### A-0cb92da927e523-B04 · Basic

**Task** Evidence supplied — a saved grid with no service label. Locate StatusHistory and label its record unit.

### A-0cb92da927e523-B05 · Basic

**Task** Evidence supplied — an active baseline editor on the verified service. Locate Movements and label its record unit.

### A-0cb92da927e523-B06 · Basic

**Task** Evidence supplied — a client title without a connection. Locate Subscriptions and label its record unit.

### A-0cb92da927e523-B07 · Basic

**Task** Evidence supplied — a baseline report from before a service change. Locate Redemptions and label its record unit.

### A-0cb92da927e523-B08 · Basic

**Task** Evidence supplied — a service label without a database name. Locate AttributeValues and label its record unit.

### A-0cb92da927e523-B09 · Basic

**Task** Evidence supplied — a current database name with no access evidence. Locate TrackingEvents and label its record unit.

### A-0cb92da927e523-B10 · Basic

**Task** Evidence supplied — two similarly named tabs on different copies. Locate FraudAlerts and label its record unit.

## Intermediate

### A-0cb92da927e523-I01 · Intermediate

**Task** Evidence supplied — a connected reference editor. Verify the namespace of Payments and state whether it represents an issued bill. Record the missing connection detail, if any.

### A-0cb92da927e523-I02 · Intermediate

**Task** Evidence supplied — an offline screenshot of the catalog. Verify the namespace of OrderItems and state whether it represents a checkout commitment. Distinguish the object label from the active catalog.

### A-0cb92da927e523-I03 · Intermediate

**Task** Evidence supplied — a live editor targeting the writable copy. Verify the namespace of Departments and state whether it represents a staff member. Name the evidence that could become stale after reconnecting.

### A-0cb92da927e523-I04 · Intermediate

**Task** Evidence supplied — a saved grid with no service label. Verify the namespace of Currencies and state whether it represents a dated local conversion rate. Identify the claim a saved file cannot support.

### A-0cb92da927e523-I05 · Intermediate

**Task** Evidence supplied — an active baseline editor on the verified service. Verify the namespace of Plans and state whether it represents a membership contract. Record where the access mode can be checked in SSMS.

### A-0cb92da927e523-I06 · Intermediate

**Task** Evidence supplied — a client title without a connection. Verify the namespace of Attendance and state whether it represents a dated compensation rate. Separate the workstation observation from the service identity.

### A-0cb92da927e523-I07 · Intermediate

**Task** Evidence supplied — a baseline report from before a service change. Verify the namespace of Segments and state whether it represents a customer membership version. State which part could change after a failover to another instance.

### A-0cb92da927e523-I08 · Intermediate

**Task** Evidence supplied — a service label without a database name. Verify the namespace of Suppliers and state whether it represents an approved product quote. Explain whether the schema alone identifies the database.

### A-0cb92da927e523-I09 · Intermediate

**Task** Evidence supplied — a current database name with no access evidence. Verify the namespace of Warehouses and state whether it represents a site-specific SKU position. Distinguish an inaccessible source from an absent object.

### A-0cb92da927e523-I10 · Intermediate

**Task** Evidence supplied — two similarly named tabs on different copies. Verify the namespace of Variants and state whether it represents a price version for a model. Indicate which editor would need an independent context check.

## Advanced

### A-0cb92da927e523-A01 · Advanced

**Task** Evidence supplied — a connected reference editor. Choose the correct register for a customer lifecycle observation from AppEvents and CustomerEvents. Assess the business impact if identical payloads are assumed to identify one person.

### A-0cb92da927e523-A02 · Advanced

**Task** Evidence supplied — an offline screenshot of the catalog. Choose the correct register for a rewards enrollment from LoyaltyTransactions and LoyaltyAccounts. Assess the business impact if the number of awards is substituted for the member count.

### A-0cb92da927e523-A03 · Advanced

**Task** Evidence supplied — a live editor targeting the writable copy. Choose the correct register for an imported file from RawRecords and Batches. Assess the business impact if duplicate entries are described as two imported files.

### A-0cb92da927e523-A04 · Advanced

**Task** Evidence supplied — a saved grid with no service label. Choose the correct register for a confirmed order header from Carts and Orders. Assess the business impact if a saved basket is called a completed purchase.

### A-0cb92da927e523-A05 · Advanced

**Task** Evidence supplied — an active baseline editor on the verified service. Choose the correct register for a rate change record from Employees and SalaryHistory. Assess the business impact if each supervisor role is counted as another employee.

### A-0cb92da927e523-A06 · Advanced

**Task** Evidence supplied — a client title without a connection. Choose the correct register for a model shared by variants from Variants and Products. Assess the business impact if a new color is counted as a new product family.

### A-0cb92da927e523-A07 · Advanced

**Task** Evidence supplied — a baseline report from before a service change. Choose the correct register for a saved shopping basket from CartItems and Carts. Assess the business impact if a three-unit line is treated as three baskets.

### A-0cb92da927e523-A08 · Advanced

**Task** Evidence supplied — a service label without a database name. Choose the correct register for a carrier organization from Shipments and Providers. Assess the business impact if each parcel is labeled as a new carrier.

### A-0cb92da927e523-A09 · Advanced

**Task** Evidence supplied — a current database name with no access evidence. Choose the correct register for a registered buyer from Preferences and Customers. Assess the business impact if absence of a choice record is reported as explicit refusal.

### A-0cb92da927e523-A10 · Advanced

**Task** Evidence supplied — two similarly named tabs on different copies. Choose the correct register for a campaign flight from Interactions and Campaigns. Assess the business impact if several clicks are interpreted as several campaigns.

## Edge cases and logical traps

### A-0cb92da927e523-E01 · Edge cases and logical traps

**Task** Evidence supplied — a connected reference editor. Check the claim that ReturnItems contains one record for a tender credit. Consider the case where one approved case includes two accepted items. Explain what the display cannot establish.

### A-0cb92da927e523-E02 · Edge cases and logical traps

**Task** Evidence supplied — an offline screenshot of the catalog. Check the claim that Payments contains one record for a processor status event. Consider the case where one tender is authorized and captured. Explain what the display cannot establish.

### A-0cb92da927e523-E03 · Edge cases and logical traps

**Task** Evidence supplied — a live editor targeting the writable copy. Check the claim that Tickets contains one record for a staff profile. Consider the case where an agent manages several open issues. Explain what the display cannot establish.

### A-0cb92da927e523-E04 · Edge cases and logical traps

**Task** Evidence supplied — a saved grid with no service label. Check the claim that Attendance contains one record for an annual compensation version. Consider the case where one worker has an observed zero-minute day and a worked day. Explain what the display cannot establish.

### A-0cb92da927e523-E05 · Edge cases and logical traps

**Task** Evidence supplied — an active baseline editor on the verified service. Check the claim that ShipmentItems contains one record for a parcel header. Consider the case where one partial parcel includes a single unit from a larger line. Explain what the display cannot establish.

### A-0cb92da927e523-E06 · Edge cases and logical traps

**Task** Evidence supplied — a client title without a connection. Check the claim that Refunds contains one record for a merchandise return approval. Consider the case where a payment is credited for only part of its value. Explain what the display cannot establish.

### A-0cb92da927e523-E07 · Edge cases and logical traps

**Task** Evidence supplied — a baseline report from before a service change. Check the claim that Products contains one record for a private label. Consider the case where a brand offers multiple models and some never sell. Explain what the display cannot establish.

### A-0cb92da927e523-E08 · Edge cases and logical traps

**Task** Evidence supplied — a service label without a database name. Check the claim that Categories contains one record for an individual model. Consider the case where one root has child categories but no direct products. Explain what the display cannot establish.

### A-0cb92da927e523-E09 · Edge cases and logical traps

**Task** Evidence supplied — a current database name with no access evidence. Check the claim that Addresses contains one record for a service location. Consider the case where one customer keeps home and office destinations. Explain what the display cannot establish.

### A-0cb92da927e523-E10 · Edge cases and logical traps

**Task** Evidence supplied — two similarly named tabs on different copies. Check the claim that Messages contains one record for a case header. Consider the case where one customer and one agent each reply. Explain what the display cannot establish.
