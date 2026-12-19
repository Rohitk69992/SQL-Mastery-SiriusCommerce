# 11 · Referential relationships

**Assessment** · I-TS-RELATION

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

## Basic

### I-TS-RELATION-B01 · Basic

**Task** Trace the customer reference in sales.Orders to its parent table and column.

### I-TS-RELATION-B02 · Basic

**Task** Identify the parent of an order line through OrderId and the business record that link describes.

### I-TS-RELATION-B03 · Basic

**Task** Which reference connects a sellable SKU to its catalog product? Name both endpoints.

### I-TS-RELATION-B04 · Basic

**Task** Identify the relationship that connects a department to the staff assigned to it.

### I-TS-RELATION-B05 · Basic

**Task** Find the account reference on a loyalty posting. Name the referenced record type.

### I-TS-RELATION-B06 · Basic

**Task** Determine which table contains the reference linking support messages to their tickets.

## Intermediate

### I-TS-RELATION-I01 · Intermediate

**Task** A customer can have multiple addresses. Identify the child field that permits the group to be traced back to one customer.

### I-TS-RELATION-I02 · Intermediate

**Task** Does the design require every customer to have a preferences record? State the allowed number per customer.

### I-TS-RELATION-I03 · Intermediate

**Task** Determine whether a purchase order can reference an absent supplier under the defined foreign key and nullability.

### I-TS-RELATION-I04 · Intermediate

**Task** Contrast an unassigned ticket with a nonexistent assigned employee using the permitted agent relationship.

### I-TS-RELATION-I05 · Intermediate

**Task** For one order, compare the maximum number of permitted invoices and payments using the declared links.

### I-TS-RELATION-I06 · Intermediate

**Task** Name the two parent tables that define each supplier-product association and identify the reference toward each.

## Advanced

### I-TS-RELATION-A01 · Advanced

**Task** Trace a review back to a sale header through the recorded business entities. List the link names in order.

### I-TS-RELATION-A02 · Advanced

**Task** Describe how a variant reaches its brand in the relationship register, including the intermediate entity.

### I-TS-RELATION-A03 · Advanced

**Task** A claim refers to a purchased item being returned. Identify both relationships needed to associate one accepted return line with its return and its original sale line.

### I-TS-RELATION-A04 · Advanced

**Task** Can a refund be traced directly to both its original tender and a merchandise return? Document the endpoints.

### I-TS-RELATION-A05 · Advanced

**Task** Explain the two different roles of hr.Employees in the manager relationship and the meaning of the nullable end.

### I-TS-RELATION-A06 · Advanced

**Task** Identify the schema path from an order to a market through its delivery address, distinct from the customer’s home market.

## Edge cases and logical traps

### I-TS-RELATION-E01 · Edge cases and logical traps

**Task** A supervisor record is absent for the root employee. Does this constitute an orphan? Refer to the manager field’s permitted state.

### I-TS-RELATION-E02 · Edge cases and logical traps

**Task** A warehouse has no stock records. Does the warehouse-to-stock relationship alone make this invalid?

### I-TS-RELATION-E03 · Edge cases and logical traps

**Task** A payment has no fraud alert. Determine whether zero alerts are permitted and how many can reference a single payment.

### I-TS-RELATION-E04 · Edge cases and logical traps

**Task** A staging record’s RawCustomer looks like a customer number. Check whether a declared link guarantees an existing customer.

### I-TS-RELATION-E05 · Edge cases and logical traps

**Task** A ticket cites a valid order and a valid customer. Do the two separate references guarantee that this customer owns that order?

### I-TS-RELATION-E06 · Edge cases and logical traps

**Task** A shipment item names a valid parcel and a valid order item. Do those direct foreign keys by themselves enforce a common order?
