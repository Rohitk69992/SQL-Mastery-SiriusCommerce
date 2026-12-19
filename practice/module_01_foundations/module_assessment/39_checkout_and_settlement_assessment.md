# Checkout and settlement assessment

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Cover sheet

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. Deliver a one-row cover sheet with text “Checkout audit” headed Report and the integer 1 headed Revision, independent of the number of sales.

**Expected output** · Report, Revision

### Q002 — Order timestamp register

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `OrderedAt datetime2(0)`

**Problem** · Write a query. Supply the checkout header identity and timestamp in that order for each purchase.

**Expected output** · Id → OrderedAt

### Q003 — Purchased line quantities

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `OrderId int` · `VariantId int` · `Qty int`

**Problem** · Write a query. A shipping clerk wants one entry per purchased line, even when two lines have the same quantity. From sales.OrderItems return OrderId, VariantId and Qty.

**Expected output** · OrderId → VariantId → Qty

### Q004 — Payment outcome file

**Difficulty** · Basic

**Source** · `finance.Payments` · `Id int` · `OrderId int` · `Status nvarchar(16)`

**Problem** · Write a query. An operations file labels the payment record “Attempt” and the checkout record “Purchase”. Supply those two identifiers in that order followed by Status from finance.Payments.

**Expected output** · Attempt → Purchase → Status

### Q005 — Vendor printing proof

**Difficulty** · Basic

**Source** · No table · supplied values only

**Problem** · Write a query. A vendor needs the exact text “Buyer’s desk” with its curved apostrophe, then the text “don't ship” with its straight apostrophe, on one row under Desk and Instruction. No customer data may enter this result.

**Expected output** · Desk, Instruction

### Q006 — Cart conversion archive

**Difficulty** · Basic

**Source** · `sales.Carts` · `Id int` · `CustomerId int` · `CreatedAt datetime2(0)` · `ConvertedOrderId int NULL`

**Problem** · Write a query. The team needs all fields of sales.Carts in catalog order for a conversion audit.

**Expected output** · Id → CustomerId → CreatedAt → ConvertedOrderId

### Q007 — Recorded states

**Difficulty** · Basic

**Source** · `sales.Orders` · `Status nvarchar(16)`

**Problem** · Write a query. Give the dispatch desk the different recorded checkout states from sales.Orders, one entry per state headed “Checkout state”, in alphabetical order under the database collation.

**Expected output** · Checkout state

### Q008 — Credit desk handoff

**Difficulty** · Basic

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. For the credit desk, use “creditFile” as the local source name on both fields from core.Customers. Return CreditLimit followed by Id.

**Expected output** · CreditLimit → Id

### Q009 — Order value register

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. Produce Id and Total for each checkout in ascending Id order.

**Expected output** · Id → Total

### Q010 — Payment chronology

**Difficulty** · Basic

**Source** · `finance.Payments` · `Id int` · `AttemptedAt datetime2(0)`

**Problem** · Write a query. All payment attempts must appear in a payment register, including failures. From finance.Payments show AttemptedAt, Id and the fixed text “unreconciled” headed Review. Most recent attempts come first, with lower Id first within each instant.

**Expected output** · AttemptedAt → Id → Review

## Intermediate

### Q011 — Delivery address pairs

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `CustomerId int` · `AddressId int`

**Problem** · Write a query. A fraud analyst wants a directory of buyer and delivery-address associations without customer names. From sales.Orders present each different CustomerId and AddressId pair once, sorted by CustomerId from low to high and then AddressId from high to low.

**Expected output** · CustomerId → AddressId

### Q012 — Earliest transitions

**Difficulty** · Intermediate

**Source** · `sales.StatusHistory` · `OrderId int` · `Status nvarchar(16)` · `ChangedAt datetime2(0)`

**Problem** · Write a query. Give the oldest nine recorded transitions from sales.StatusHistory. Return OrderId, ChangedAt and Status. At one instant, favor lower OrderId.

**Expected output** · OrderId → ChangedAt → Status

### Q013 — Largest packing lines

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `OrderId int` · `VariantId int` · `Qty int`

**Problem** · Write a query. Supply a packing sample from sales.OrderItems covering the first eight lines by highest Qty and every other line tied on that measure at the boundary. Show Qty, OrderId and VariantId. Keep larger quantities first and allow any order within each quantity.

**Expected output** · Qty → OrderId → VariantId

### Q014 — Credit reconciliation window

**Difficulty** · Intermediate

**Source** · `finance.Refunds` · `Id int` · `PaymentId int` · `Amount decimal(19,2)`

**Problem** · Write a query. The returns desk finished exactly 17 entries in finance.Refunds. Supply the next six at most, using most negative Amount first and then increasing Id. Show Id, PaymentId and the signed Amount headed “Credit USD”.

**Expected output** · Id → PaymentId → Credit USD

### Q015 — Parcel quantity copies

**Difficulty** · Intermediate

**Source** · `logistics.ShipmentItems` · `ShipmentId int` · `OrderItemId int` · `Qty int`

**Problem** · Write a query. For a data handoff from logistics.ShipmentItems show ShipmentId, OrderItemId and two copies of Qty, once under Booked and once under Reviewed. Include only stored allocations.

**Expected output** · ShipmentId → OrderItemId → Booked → Reviewed

### Q016 — Packing materials

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. For sales.OrderItems, the warehouse supplies two free samples per line plus three labels per purchased unit. Return Id, the total number of labels for the purchased units and the combined count of labels and samples.

**Expected output** · Id → Value 2 → Value 3

### Q017 — Unpaired units

**Difficulty** · Intermediate

**Source** · `sales.CartItems` · `CartId int` · `VariantId int` · `Qty int`

**Problem** · Write a query. For every sales.CartItems record show CartId, VariantId, Qty, the number of complete pairs and the number of unpaired pieces. Display larger leftovers first, then CartId and VariantId in increasing order.

**Expected output** · CartId → VariantId → Qty → Value 4 → Value 5

### Q018 — Competing rebates

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. Compare a USD 5 rebate on a checkout with a 5 percent rebate on its original value. From sales.Orders give Id, Total, the balance under the fixed rebate and the balance under the proportional rebate. Allow negative balances.

**Expected output** · Id → Total → Value 3 → Value 4

### Q019 — Refund reversal

**Difficulty** · Intermediate

**Source** · `finance.Refunds` · `ReturnId int` · `Amount decimal(19,2)`

**Problem** · Write a query. A reversal file cancels each existing finance.Refunds posting and charges a separate USD 0.50 processing fee to the customer. Show ReturnId, Amount, the opposite posting and the combined customer debit in USD. Preserve fractional cents if present.

**Expected output** · ReturnId → Amount → Value 3 → Value 4

### Q020 — Per-unit allowances

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `OrderId int` · `VariantId int` · `Qty int` · `Discount decimal(19,2)`

**Problem** · Write a query. For each sales.OrderItems record show OrderId, VariantId and the fractional discount per unit headed “Unit allowance”. Put the highest per-unit allowances first, resolving equal values by increasing VariantId then increasing OrderId.

**Expected output** · OrderId → VariantId → Unit allowance

## Advanced

### Q021 — Settlement fees

**Difficulty** · Advanced

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)` · `AttemptedAt datetime2(0)`

**Problem** · Write a query. The settlement desk charges a flat USD 0.40 and withholds 2 percent of the attempted amount after deducting a flat USD 0.40. Compare with applying the percentage to the entire attempt before deducting the same flat fee. From finance.Payments show Id and the two resulting net amounts, in policy order, for the 12 greatest original amounts. Prefer earlier attempts then larger Id on ties.

**Expected output** · Id → Value 2 → Value 3

### Q022 — Additional merchandise savings

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. A supplier grants an additional 8 percent off the merchandise remaining after the recorded line discount. Use sales.OrderItems with “sale” as the local source name on every stored field. Show Id, gross line value, extra saving and final charge. Sort by final charge descending then Id ascending.

**Expected output** · Id → Value 2 → Value 3 → Value 4

### Q023 — Tender combinations

**Difficulty** · Advanced

**Source** · `finance.Payments` · `MethodId int` · `Status nvarchar(16)`

**Problem** · Write a query. For finance.Payments the desk wants the second page of different MethodId and Status pairs, three pairs per page. Sort by Status alphabetically and then MethodId ascending. Return Status headed Outcome followed by MethodId headed Channel. Include a short last page if necessary.

**Expected output** · Outcome → Channel

### Q024 — Partner allocations

**Difficulty** · Advanced

**Source** · `finance.Refunds` · `PaymentId int` · `ReturnId int` · `Amount decimal(19,2)`

**Problem** · Write a query. Prepare two independent refund allocations of 35 percent and 65 percent of the positive magnitude. Show PaymentId, ReturnId and these two shares for the largest 1 percent of finance.Refunds by magnitude, rounding the row count upward. Resolve ties with lower ReturnId first and stay within that count.

**Expected output** · PaymentId → ReturnId → Value 3 → Value 4

### Q025 — Review batch positions

**Difficulty** · Advanced

**Source** · `sales.Orders` · `Id int`

**Problem** · Write a query. An order ships in numbered review batches of twelve based on its positive Id, with Id 1 in batch 1, slot 1 and Id 12 in batch 1, slot 12. From sales.Orders return Id, its one-based batch and one-based slot. Display the rows by slot ascending, then batch ascending.

**Expected output** · Id → Value 2 → Value 3

### Q026 — Merchandise variance

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `OrderId int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A warehouse wants a second look at the first 15 sales.OrderItems by largest difference between gross line value and a benchmark of USD 20 per unit. Include every tie on this signed difference at the cutoff. Return OrderId, Id and this difference headed Variance, highest first. Peer order is free.

**Expected output** · OrderId → Id → Variance

### Q027 — Dispatch commitment file

**Difficulty** · Advanced

**Source** · `logistics.Shipments` · `ShippedAt datetime2(0)` · `PromisedAt datetime2(0)` · `TrackingCode nvarchar(40)`

**Problem** · Write a query. For logistics.Shipments return TrackingCode and PromisedAt for positions 16 through 30 inclusive in earliest promised order. When promises match, favor shipments dispatched later, then the alphabetically earlier tracking code. The consumer must see no dispatch timestamp.

**Expected output** · TrackingCode → PromisedAt

### Q028 — Installment options

**Difficulty** · Advanced

**Source** · `sales.Orders` · `Id int` · `OrderedAt datetime2(0)` · `Total decimal(19,2)`

**Problem** · Write a query. From sales.Orders model a payment in three equal fractional installments with a USD 1 processing charge on each. Compare with charging USD 1 once before splitting. Give Id and the two per-installment bills in that order. Return the ten smallest original totals, favoring newer orders and then lower Id.

**Expected output** · Id → Value 2 → Value 3

### Q029 — Replacement program

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. For sales.OrderItems a replacement program gives two additional units at the stored price and doubles the single recorded line discount. Show Id, original net, replacement net and the signed increase in net. Sort by increase from high to low and then Id from low to high.

**Expected output** · Id → Value 2 → Value 3 → Value 4

### Q030 — Offset postings

**Difficulty** · Advanced

**Source** · `finance.PaymentTransactions` · `Id int` · `PaymentId int` · `EventType nvarchar(16)` · `Amount decimal(19,2)` · `OccurredAt datetime2(0)`

**Problem** · Write a query. A reconciliation file must preserve one row per event in finance.PaymentTransactions. Show PaymentId, EventType, Amount and its equal opposite under “Offset USD”. Give the third group of ten in descending OccurredAt order with Id ascending as the final priority.

**Expected output** · PaymentId → EventType → Amount → Offset USD

## Edge

### Q031 — Raw key reconciliation

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `ExternalId nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. A pre-import audit of staging.RawRecords needs every different ExternalId and RawStatus pair, alphabetically by ExternalId then RawStatus. Use database equality for case and padding. Any stored representative of an equal pair is acceptable.

**Expected output** · ExternalId → RawStatus

### Q032 — Padded display names

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `FullName nvarchar(100)` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. The address-label vendor needs Id, Nickname and FullName from core.Customers. Start with missing nicknames, then use ascending nickname order under the database collation, then descending Id throughout each tie. Keep empty and padded inputs byte-for-byte as stored.

**Expected output** · Id → Nickname → FullName

### Q033 — Cancelled print run

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. The service desk tests a cancelled print run. From sales.Orders supply a result with headings Purchase and Balance derived from Id and Total, in that order, with a strict capacity of zero.

**Expected output** · Purchase → Balance

### Q034 — Credit stress test

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. A credit stress model cuts every limit in half and then deducts a USD 20 purchase. From core.Customers show Id, CreditLimit and the remaining headroom. Missing limits leave headroom unknown. Rank missing outcomes first, then known headroom lowest first, breaking all ties by smaller Id. Keep all outcomes, including negative balances and the largest known limit.

**Expected output** · Id → CreditLimit → Value 3

### Q035 — Discount combinations

**Difficulty** · Edge cases and logical traps

**Source** · `sales.OrderItems` · `OrderId int` · `Discount decimal(19,2)`

**Problem** · Write a query. In sales.OrderItems review the smallest recorded line discounts including zero. Nominal capacity is four different OrderId and Discount combinations, with all equal discounts at the boundary included. Show Discount then OrderId. Keep ascending discount priority and no further order.

**Expected output** · Discount → OrderId

### Q036 — Stock correction

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. An outbound stock correction reverses each inventory.Movements quantity and removes one more unit. Return Id, QtyDelta, corrected signed movement, signed whole groups of three truncated toward zero and the signed residual in units. Include both directions and exact multiples. Lower Id values come first.

**Expected output** · Id → QtyDelta → Value 3 → Value 4 → Value 5

### Q037 — Exhausted intake

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int` · `RawDate nvarchar(40) NULL` · `RawAmount nvarchar(40) NULL`

**Problem** · Write a query. A feed reader has consumed six staging.RawRecords in ascending Id order. Return up to three more with Id, RawDate and RawAmount under their original names. Preserve invalid text. An exhausted reader must receive the same headings without a fabricated record.

**Expected output** · Id → RawDate → RawAmount

### Q038 — Simultaneous events

**Difficulty** · Edge cases and logical traps

**Source** · `analytics.AppEvents` · `Id int` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. A timeline for checkout monitoring uses analytics.AppEvents. Show OccurredAt with its stored offset, EventType and Id. Sort all events by absolute instant, latest first, then Id ascending. Treat simultaneous instants as peers regardless of displayed offset.

**Expected output** · OccurredAt → EventType → Id

### Q039 — Unconverted baskets

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Carts` · `CustomerId int` · `CreatedAt datetime2(0)` · `ConvertedOrderId int NULL`

**Problem** · Write a query. A conversion auditor needs the first 18 baskets in sales.Carts by ascending ConvertedOrderId, with unknown references first. Include the full boundary group, even if all its references are missing. Show ConvertedOrderId, CustomerId and CreatedAt. Keep the stated priority and allow any order within each group.

**Expected output** · ConvertedOrderId → CustomerId → CreatedAt

### Q040 — Receipt punctuation

**Difficulty** · Edge cases and logical traps

**Source** · No table · supplied values only

**Problem** · Write a query. A receipt footer must reproduce the literal text “-- buyer's copy `/* paid */`” including the spaces, punctuation and comment markers but without the outer quotes. Return one row with that text headed “Receipt note” and the exact decimal 0.00 headed “Amount USD”.

**Expected output** · Receipt note, Amount USD
