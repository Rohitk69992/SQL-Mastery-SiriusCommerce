# 16 · Multipart object names

**Assessment** · I-TS-NAMES

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-NAMES-B01 · Basic

**Task** In the displayed name SiriusCommerce.sales.Orders, identify the database component.

### I-TS-NAMES-B02 · Basic

**Task** Record the local schema and object components of core.Customers in that order.

### I-TS-NAMES-B03 · Basic

**Task** Place the verified instance, baseline database and sales schema in outer-to-inner order for an inventory label.

### I-TS-NAMES-B04 · Basic

**Task** Distinguish the role of the last component in finance.Payments from the role of the first.

## Intermediate

### I-TS-NAMES-I01 · Intermediate

**Task** Produce a database-qualified object name for the support message register within the reference database.

### I-TS-NAMES-I02 · Intermediate

**Task** An export configuration uses Orders alone. State which naming scopes the text itself leaves unspecified.

### I-TS-NAMES-I03 · Intermediate

**Task** Compare sales.Orders with SiriusCommerce.sales.Orders. Identify the additional guarantee supplied by the longer name.

### I-TS-NAMES-I04 · Intermediate

**Task** A connection string names an instance but a dictionary entry names a schema. Determine whether either can substitute for the other in an object address.

## Advanced

### I-TS-NAMES-A01 · Advanced

**Task** Interpret the parts of [SiriusCommerce].[catalog].[Variants] and record which one determines the product domain.

### I-TS-NAMES-A02 · Advanced

**Task** A remote inventory uses the abstract label HostA.DatabaseB.SchemaC.ObjectD. Identify what changes when only DatabaseB is replaced. No remote access is needed.

### I-TS-NAMES-A03 · Advanced

**Task** A developer writes SiriusCommerce..Orders. Identify the omitted part and why the intended sales namespace is not guaranteed.

### I-TS-NAMES-A04 · Advanced

**Task** A proposal would rename the editor tab to finance.Invoices. Does that supply a database-qualified source identity? Identify the missing scope.

## Edge cases and logical traps

### I-TS-NAMES-E01 · Edge cases and logical traps

**Task** A literal object name contains a period in the hypothetical label [sandbox].[April.Orders]. Count the name components and give the literal object text.

### I-TS-NAMES-E02 · Edge cases and logical traps

**Task** Two catalogs have the same two-part table name. Which qualifier distinguishes them on the same service, and what further context is needed across services?

### I-TS-NAMES-E03 · Edge cases and logical traps

**Task** An inventory records the database and table but omits the owner namespace. Explain why a three-part name cannot be reconstructed reliably from those two labels alone.

### I-TS-NAMES-E04 · Edge cases and logical traps

**Task** A handoff describes [sales.Orders] as a two-part reference. Distinguish the number of delimited identifiers from the number of visible words.
