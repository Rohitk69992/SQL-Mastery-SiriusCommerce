# 04 · Schemas and identifiers

**Assessment** · I-TS-SCHEMA

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

## Basic

### I-TS-SCHEMA-B01 · Basic

**Task** Find the schema that contains Orders. Record the two-part table name.

### I-TS-SCHEMA-B02 · Basic

**Task** Identify the catalog object that holds sellable SKUs. Give its schema and table labels separately.

### I-TS-SCHEMA-B03 · Basic

**Task** Locate employee attendance in the dictionary. Report the object name exactly as it is registered.

### I-TS-SCHEMA-B04 · Basic

**Task** Identify the namespace shared by invoices and payments. Record both qualified names.

### I-TS-SCHEMA-B05 · Basic

**Task** The support team needs the message store rather than the ticket list. Give its exact dictionary heading.

## Intermediate

### I-TS-SCHEMA-I01 · Intermediate

**Task** A buyer typed dbo.Products into a catalog search. Which part of the name disagrees with the dictionary?

### I-TS-SCHEMA-I02 · Intermediate

**Task** Distinguish the schema for outbound shipments from the one for warehouse purchasing.

### I-TS-SCHEMA-I03 · Intermediate

**Task** A vendor asks for the return register and the refund register. Record the two different namespaces in business order.

### I-TS-SCHEMA-I04 · Intermediate

**Task** A request lists sales as a table. Classify the name and give one valid full object name beneath it.

### I-TS-SCHEMA-I05 · Intermediate

**Task** Write the two-part name for the stock balance table with each identifier independently bracketed.

## Advanced

### I-TS-SCHEMA-A01 · Advanced

**Task** Compare the names [sales.Orders] and [sales].[Orders]. How many identifier parts does each spelling represent?

### I-TS-SCHEMA-A02 · Advanced

**Task** A mapping document substitutes Customer for Customers. Determine whether the correction concerns the schema, the object or both.

### I-TS-SCHEMA-A03 · Advanced

**Task** A ticket incorrectly routes customer activity to core. Locate the event history in the actual catalog and identify the incorrect assumption.

### I-TS-SCHEMA-A04 · Advanced

**Task** Report which namespace separates untrusted imported records from the enterprise customer directory. Give the exact names of both tables.

### I-TS-SCHEMA-A05 · Advanced

**Task** An analyst assumes subscription plans and marketing campaigns share a namespace. Verify the claim with the registered object names.

## Edge cases and logical traps

### I-TS-SCHEMA-E01 · Edge cases and logical traps

**Task** The stock table and its containing schema use the same word with different capitalization. Transcribe both parts with their original casing and explain their roles.

### I-TS-SCHEMA-E02 · Edge cases and logical traps

**Task** A quoted display label reads “Order Items”. Determine whether that exact identifier exists and give the registered spelling of the corresponding object.

### I-TS-SCHEMA-E03 · Edge cases and logical traps

**Task** A legacy tool removes all periods from qualified names. Explain which distinction it loses for hr.Employees.

### I-TS-SCHEMA-E04 · Edge cases and logical traps

**Task** A future table would have the literal name Year.End inside sandbox. Show its unambiguous delimited object reference without creating anything.

### I-TS-SCHEMA-E05 · Edge cases and logical traps

**Task** A proposed identifier inside sales is named Client]Copy. Write the properly bracketed two-part reference for review only.
