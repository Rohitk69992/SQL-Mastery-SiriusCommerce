# 09 · Row identity

**Assessment** · I-TS-KEY

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

## Basic

### I-TS-KEY-B01 · Basic

**Task** Identify the declared primary key for core.Customers and distinguish it from the display name.

### I-TS-KEY-B02 · Basic

**Task** Record the alternative unique customer attribute that would identify a registration in an email-based feed.

### I-TS-KEY-B03 · Basic

**Task** In catalog.Variants, identify the business-facing key that distinguishes sellable items.

### I-TS-KEY-B04 · Basic

**Task** Determine whether a shipment is identified uniquely by its tracking code under the declared rules.

### I-TS-KEY-B05 · Basic

**Task** Find the key that distinguishes a department record internally and a separate declared unique label.

### I-TS-KEY-B06 · Basic

**Task** Can a repeated timestamp alone identify an application event? Cite the available identity field.

## Intermediate

### I-TS-KEY-I01 · Intermediate

**Task** A clerk proposes using FullName as the customer record key. Does the dictionary guarantee the proposed identity?

### I-TS-KEY-I02 · Intermediate

**Task** For sales.OrderItems, identify the declared business combination that cannot repeat within one order.

### I-TS-KEY-I03 · Intermediate

**Task** Can a currency code be used as a business identifier independently of the generated row number? Cite the constraint evidence.

### I-TS-KEY-I04 · Intermediate

**Task** A warehouse bin list uses only the variant number as its key. Which part of the declared stock identity has been omitted?

### I-TS-KEY-I05 · Intermediate

**Task** Name the stable identifier a customer extract should retain when email addresses may change.

### I-TS-KEY-I06 · Intermediate

**Task** A review feed uses OrderItemId to identify the reviewed sale. Can two review rows legally share it under the current design?

## Advanced

### I-TS-KEY-A01 · Advanced

**Task** A compensation upload is keyed by employee and annual pay. Compare this to the declared version key and identify why equal rates may recur.

### I-TS-KEY-A02 · Advanced

**Task** A registry proposes city alone as a global market key. Determine the smallest documented alternative involving city.

### I-TS-KEY-A03 · Advanced

**Task** A price revision arrives for a product on an existing effective date under a new row number. Identify the independent uniqueness conflict.

### I-TS-KEY-A04 · Advanced

**Task** Explain why the same attribute can be recorded for different variants but not twice under the same declared variant-attribute combination.

### I-TS-KEY-A05 · Advanced

**Task** A data steward wants one employee attendance identity that survives corrections to MinutesWorked. Give both available declared choices.

### I-TS-KEY-A06 · Advanced

**Task** A supplier revises a quoted cost without changing the product. Which declared identity fields should stay fixed to describe the same sourcing arrangement?

## Edge cases and logical traps

### I-TS-KEY-E01 · Edge cases and logical traps

**Task** A raw record arrives with no ExternalId. Which identifier can still distinguish the received occurrence, and is ExternalId guaranteed unique?

### I-TS-KEY-E02 · Edge cases and logical traps

**Task** Two application events carry the same time, type and payload. Does the declared key require the events to be collapsed?

### I-TS-KEY-E03 · Edge cases and logical traps

**Task** A product and a customer have identical numeric Id values. State whether this violates either table’s declared identity.

### I-TS-KEY-E04 · Edge cases and logical traps

**Task** A second invoice uses a new Id for the same OrderId. Does a fresh primary key make this a valid distinct invoice under the dictionary?

### I-TS-KEY-E05 · Edge cases and logical traps

**Task** A payment retry shares an order and method with an earlier attempt. Identify whether those two attributes form a declared uniqueness constraint.

### I-TS-KEY-E06 · Edge cases and logical traps

**Task** A second stock movement occurs for the same inventory record at the same instant but for a different reason. Does the composite unique rule alone prohibit it?
