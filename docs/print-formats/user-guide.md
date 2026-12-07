# Printing business documents with Reybill

## Company setup

Complete Company before issuing documents:

- Company name, logo, Tax ID, telephone, email and website.
- Registration Details, with separate lines for register court and HRB number,
  legal form and registered seat, and managing directors.
- An Address linked to Company with **Is Your Company Address** selected. Mark
  the billing/office address as primary and configure a shipping address where needed.
- A Bank with SWIFT/BIC and a Bank Account with IBAN, Company, **Is Company Account**
  and **Is Default**. The account must be active and linked to the company's bank ledger.

Use fictional identities and bank accounts only in a demo environment. A GiroCode
prefills a transfer; it does not authorize or send a payment.

## Items and parties

For wholesale documents, complete item barcodes/EAN, customer item codes, supplier
part numbers, batches and expiry dates (MHD). Configure unit conversions such as
one Carton = 12 Nos. Add weight per unit, weight unit, customs tariff number and
country of origin when relevant. Pick lists sort by warehouse and item and show
batch expiry. Delivery notes omit prices.

Create invoices from delivery notes so delivery dates, order references and batch
data carry over. Enter actual service start/end dates where supported; otherwise
the preview warns when it must assume the invoice date.

## Selecting a format and language

Open a document, choose Print, then the matching **Reybill …** format. The six
formats support German and English. Choose the print-dialog language, or set the
Customer/Supplier **Print Language**; unsupported languages fall back to English.

The installer preserves another selected default format. To adopt a Reybill format
on such a document type, choose it and use **Set as Default** deliberately.

The font setting is **Google Font = Inter**. Keep the supplied page margins:
12 mm top, 45 mm bottom, 25 mm left and 20 mm right. Do not edit the margin fields;
the shared stylesheet supplies the PDF margins. Review both preview and download
before sending a document.

## Bank choice and reprints

The optional **Bank Account** field on invoices, order confirmations and dunnings
lists active company accounts. Changing the Company clears the selection. For a
new invoice or dunning, saving selects the default company account if the selected
account is missing, inactive or belongs elsewhere; otherwise the oldest active
account with an IBAN is used.

Submitting a new invoice or dunning stores the selected account's holder, bank
name, IBAN and BIC. Later bank-master edits do not change these printed payment
details. Correct a submitted document through the normal cancel/amend workflow.
Existing submitted documents are not silently backfilled and continue using their
previous selection/live fallback. Open balances remain current for payment purposes.

Use **Intro Text** on an invoice to replace its introductory sentence.

## Taxes and preview checks

The layout presents saved taxes; it does not determine the correct tax treatment.
Automatic notes recognize intra-EU, export and reverse-charge cases from the party,
country and tax data. Tax Category names can contain these case keywords:
`Kleinunternehmer`, `Reverse Charge` or `13b`, `Innergemeinschaft`, `Ausfuhr`,
`Export` or `Drittland`. A category name changes printed explanatory wording; it
must match the tax rows on the document.

The red **Check mandatory details** box identifies missing addresses, registration
or tax details and assumed service/delivery dates. The yellow **No GiroCode because**
box explains a missing/invalid bank account, non-EUR document or no amount due.
Both boxes are preview aids and are omitted from the PDF. Resolve their content
before issuing a real document; their disappearance from the PDF does not resolve
the underlying data gap.

Paid invoices and credit notes omit the GiroCode. Partial-payment codes use the
remaining amount, and unpaid EUR dunnings include their saved fee and interest.

## Dunning

The highest overdue-row level selects the title: level 1 **Zahlungserinnerung**,
level 2 **Mahnung**, and level 3 or higher **Letzte Mahnung**. The printed deadline
is posting date plus seven days. The native Dunning Type supplies fee, interest
and the body/closing texts. Configure its texts for each desired language; the
format uses the saved text as supplied and otherwise its built-in translation.

## Customization

Duplicate a managed format, give the copy a distinct name, edit the copy and select
it as the document type's default. Migrations update the six managed originals
and preserve your different default choice. Do not edit managed formats expecting
those edits to survive migration.

## Staging smoke check

For each of the six formats, preview and download in German and English. Compare
margins, Inter typography, number labels, totals, dates and footer positioning.
Use a long invoice to check footer company/tax details and page numbers on every
page. Compare delivery-note output to confirm there are no prices. Scan an unpaid
EUR invoice and dunning in a banking app and verify holder, IBAN, amount and
reference; do not send the transfer. Also check a paid invoice and a credit note
have no GiroCode. This visual and banking-app review is performed by the reviewer.
