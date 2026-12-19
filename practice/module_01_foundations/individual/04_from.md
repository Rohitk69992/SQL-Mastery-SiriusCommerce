# FROM

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed.

## Basic

### Q001 — Department directory

**Difficulty** · Basic

**Source** · `hr.Departments` · `Id int` · `Label nvarchar(50)`

**Problem** · Write a query. Provide the full department directory, including units without employees. Include all stored columns in catalog order.

**Expected output** · Id → Label

### Q002 — Plan catalog

**Difficulty** · Basic

**Source** · `sales.Plans` · `Id int` · `Label nvarchar(40)` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. Supply every subscription offer, including plans with no monthly charge. Include all stored columns in catalog order.

**Expected output** · Id → Label → MonthlyFee

### Q003 — Currency directory

**Difficulty** · Basic

**Source** · `finance.Currencies` · `Id int` · `Code nvarchar(3)` · `Label nvarchar(40)`

**Problem** · Write a query. Retrieve the currency directory independently of dated exchange rates. Include all stored columns in catalog order.

**Expected output** · Id → Code → Label

## Intermediate

### Q004 — Brand register

**Difficulty** · Intermediate

**Source** · `catalog.Brands` · `Id int` · `Label nvarchar(50)`

**Problem** · Write a query. The product team needs one complete record per brand, independent of the number of models it sells. Include all stored columns in catalog order.

**Expected output** · Id → Label

### Q005 — Configured tender methods

**Difficulty** · Intermediate

**Source** · `finance.PaymentMethods` · `Id int` · `Label nvarchar(30)`

**Problem** · Write a query. Export every configured payment method. Failed and repeated attempts must have no effect on the export. Include all stored columns in catalog order.

**Expected output** · Id → Label

### Q006 — Root categories

**Difficulty** · Intermediate

**Source** · `catalog.Categories` · `Id int` · `Label nvarchar(70)` · `ParentId int NULL`

**Problem** · Write a query. Provide the category hierarchy in its original form, retaining nodes without a parent. Include all stored columns in catalog order.

**Expected output** · Id → Label → ParentId

## Advanced

### Q007 — Storage network

**Difficulty** · Advanced

**Source** · `inventory.Warehouses` · `Id int` · `Label nvarchar(60)` · `MarketId int`

**Problem** · Write a query. The receiving planner needs storage sites. Keep one complete record per warehouse regardless of how many variants are stocked. Include all stored columns in catalog order.

**Expected output** · Id → Label → MarketId

### Q008 — Market configuration

**Difficulty** · Advanced

**Source** · `core.Markets` · `Id int` · `Country nvarchar(40)` · `City nvarchar(60)` · `ZoneName nvarchar(64)` · `CurrencyId int`

**Problem** · Write a query. Prepare market configuration for a new region. Include all city, currency and time-zone data without customer address details. Include all stored columns in catalog order.

**Expected output** · Id → Country → City → ZoneName → CurrencyId

### Q009 — File handoff

**Difficulty** · Advanced

**Source** · `staging.Batches` · `Id int` · `SourceName nvarchar(80)` · `ImportedAt datetime2(0)`

**Problem** · Write a query. Supply the register of imported files. A file with many received lines still contributes just its own complete header. Include all stored columns in catalog order.

**Expected output** · Id → SourceName → ImportedAt

## Edge

### Q010 — Raw intake

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int` · `BatchId int` · `ExternalId nvarchar(40) NULL` · `RawDate nvarchar(40) NULL` · `RawAmount nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. Read all incoming records without cleaning malformed fields. Retain every occurrence of a repeated external reference. Include all stored columns in catalog order.

**Expected output** · Id → BatchId → ExternalId → RawDate → RawAmount → RawCustomer → RawStatus

### Q011 — Rate archive

**Difficulty** · Edge cases and logical traps

**Source** · `finance.ExchangeRates` · `Id int` · `CurrencyId int` · `EffectiveOn date` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Archive all monthly currency quotations. A change in the rate must never replace a previous observation in the export. Include all stored columns in catalog order.

**Expected output** · Id → CurrencyId → EffectiveOn → UnitsPerUSD

### Q012 — Issued offers

**Difficulty** · Edge cases and logical traps

**Source** · `marketing.Coupons` · `Id int` · `CampaignId int` · `Code nvarchar(24)` · `PercentOff int` · `ExpiresOn date`

**Problem** · Write a query. Provide every issued coupon definition, including unused codes and expired offers. Do not expand a code into individual redemptions. Include all stored columns in catalog order.

**Expected output** · Id → CampaignId → Code → PercentOff → ExpiresOn
