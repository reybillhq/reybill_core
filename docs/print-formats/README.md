# Reybill print formats

Phase 1 includes six shared German and English document layouts.

| Format | Document | Purpose |
|---|---|---|
| Reybill Invoice | Sales Invoice | Invoice or credit note, payment details and GiroCode |
| Reybill Order Confirmation | Sales Order | Order confirmation |
| Reybill Delivery Note | Delivery Note | Delivery or return document, without prices |
| Reybill Dunning | Dunning | Reminder, dunning or final reminder with GiroCode |
| Reybill Purchase Order | Purchase Order | Supplier purchase order |
| Reybill Pick List | Pick List | Internal picking sheet with warehouse, batch and expiry |

Installation and migration create the formats and optional document fields. Empty
or Standard defaults become the corresponding Reybill format. An existing custom
choice stays selected. Managed formats update from their app templates; duplicate
one to customize it.

See the [user guide](user-guide.md), [developer guide](developer.md) and
[validation record](validation.md). These formats display existing document data;
they do not recalculate accounting, choose tax treatment or send payments.
