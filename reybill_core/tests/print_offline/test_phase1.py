"""Phase 1 print formats: render with sample documents (DE + EN), assert content, decode GiroCodes, write preview HTML."""
import copy, json, re, sys
from datetime import timedelta

import os, sys
ROOT = os.environ.get("REYBILL_APP_ROOT") or os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
PRINT = os.path.join(ROOT, "reybill_core", "templates", "print")
OUT = os.environ.get("REYBILL_TEST_OUT") or os.path.join(os.path.dirname(__file__), "_out")
os.makedirs(OUT, exist_ok=True)
FORMATS = os.path.join(PRINT, "formats")
CSS = open(os.path.join(PRINT, "rb_print.css"), encoding="utf-8").read()

sys.argv = ["x", f"{FORMATS}/reybill_invoice.html", os.path.join(PRINT, "rb_print.css")]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "suite_invoice.py")).read()
exec(compile(src[: src.index("out, secs = render()")], "stub", "exec"))  # stub DB, frappe, Doc, items, base, render(...)

frappe["utils"]["add_days"] = lambda d, n: getdate(d) + timedelta(days=n)
_old_getdate = frappe["utils"]["getdate"]
frappe["utils"]["getdate"] = lambda v: _old_getdate(str(v)[:10]) if not hasattr(v, "year") else v
DBT["Supplier"] = {"SUP-ES-01": D(tax_id="ESB12345678"), "SUP-CN-01": D(tax_id=None)}
DBT["Customer"] = {"CUST-00017": D(tax_id="DE987654321")}
DBT["Address"]["Sup-Spain"] = D(address_line1="Calle Mayor 4", address_line2=None, pincode="41001", city="Sevilla", country="Spain", address_title="Aceites del Sur S.L.")
DBT["Address"]["Sup-China"] = D(address_line1="88 Harbour Road", address_line2=None, pincode="200000", city="Shanghai", country="China")
DBT["Sales Invoice"]["ACC-SINV-2026-00030"] = D(posting_date="2026-10-15")
DBT["Sales Invoice"]["ACC-SINV-2026-00035"] = D(posting_date="2026-10-28")
DBT["Item"]["OLV-5L"]["is_stock_item"] = 1

def render_fmt(name, doc, lang="de"):
	tpl = env.from_string(open(f"{FORMATS}/{name}.html", encoding="utf-8").read())
	frappe["lang"] = lang
	return tpl.render(doc=doc, frappe=frappe, json=json, _=lambda s: s)

def preview(name, html):
	body = html[: html.index('<div id="footer-html"')]
	foot = re.search(r'<div id="footer-html".*$', html, re.S).group(0).replace('id="footer-html" class="visible-pdf"', 'class="rb-footer-sim"')
	open(os.path.join(OUT, f"preview_{name}.html"), "w", encoding="utf-8").write(
		f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>.print-format td,.print-format th{{padding:6px}} .print-format p{{margin:3px 0}} .hidden-pdf{{display:none}}</style>'
		f'<style>{CSS}</style></head><body><div class="print-format">{body}<div style="margin-top:12mm">{foot}</div></div></body></html>')

def qr_of(html):
	import cairosvg, cv2, numpy as np
	svg = re.search(r"<svg.*?</svg>", html, re.S).group(0)
	png = cairosvg.svg2png(bytestring=svg.encode(), output_width=600, output_height=600)
	return cv2.QRCodeDetector().detectAndDecode(cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR))[0]

def must(html, *needles):
	for n in needles:
		assert n in html, f"missing: {n!r}"
	assert "{{" not in html and "Undefined" not in html, re.findall(r".{80}(?:\{\{|Undefined).{80}", html)[:2]

w_items = [
	Doc(**{**items[0].__dict__, "dn_detail": "dni-1", "customer_item_code": "K-778", "uom": "Carton", "stock_uom": "Nos",
	       "conversion_factor": 12, "sales_order": "SO-0001", "delivery_note": "MAT-DN-2026-00080", "against_sales_order": "SO-0001",
	       "delivery_date": "2026-12-01", "schedule_date": "2026-12-15", "supplier_part_no": "AS-OLV5"}),
	Doc(**{**items[1].__dict__, "sales_order": "SO-0001", "against_sales_order": "SO-0001", "delivery_date": "2026-12-01", "schedule_date": "2026-12-15"}),
	Doc(**{**items[2].__dict__, "delivery_date": "2026-12-05", "schedule_date": "2026-12-15"}),
]

# ---------------- Sales Invoice (regression) ----------------
inv = Doc(**{**copy.deepcopy(base), "items": copy.deepcopy(w_items), "shipping_address_name": "Kunde-Lager", "incoterm": "DAP", "named_place": "Hamburg", "total_net_weight": 412.5})
o = render_fmt("reybill_invoice", inv); must(o, "Rechnung ACC-SINV-2026-00042", "Charge L2403", "Lieferanschrift:", "zzgl. USt 7&nbsp;% auf")
assert qr_of(o).endswith("EUR2578.00\n\n\nRechnung ACC-SINV-2026-00042"); preview("invoice_de", o)

# ---------------- Delivery Note ----------------
dn = Doc(doctype="Delivery Note", name="MAT-DN-2026-00080", docstatus=1, company="Muster Lebensmittel GmbH", company_address="Muster-Billing",
	customer="CUST-00017", customer_name="Al-Nour Feinkost Großhandel GmbH", customer_address="Kunde-Billing", shipping_address_name="Kunde-Lager",
	contact_person="C-1", contact_display="Oliver Weiss", posting_date="2026-11-30", po_no="PO-5531", po_date="2026-11-28", currency="EUR",
	items=[Doc(**{**i.__dict__, "dn_detail": None, "batch_no": "L2403" if i.idx == 1 else None, "serial_and_batch_bundle": None}) for i in copy.deepcopy(w_items)],
	taxes=[], net_total=2406.0, total_net_weight=412.5, incoterm="DAP", named_place="Hamburg", transporter_name="Spedition Nord GmbH", lr_no="SN-77812",
	vehicle_no="HH-SN 412", driver_name="K. Brandt", is_return=0, instructions="Anlieferung Rampe 3, Mo–Fr 6–14 Uhr", terms=None)
o = render_fmt("reybill_delivery_note", dn)
must(o, "Lieferschein MAT-DN-2026-00080", "Al-Nour Zentrallager", "Lagerweg 9", "Rechnungsanschrift:", "Großmarktstraße 5", "Auftrags-Nr.</td><td>SO-0001",
	"Charge L2403 · MHD 31.05.2027", "Spediteur: Spedition Nord GmbH", "Sendungs-Nr.: SN-77812", "Bitte prüfen Sie die Ware sofort",
	"Ware vollständig und in einwandfreiem Zustand erhalten", "Name in Druckbuchstaben", "unser Eigentum", "Sehr geehrter Herr Weiss,", "Anlieferung Rampe 3")
assert "€" not in o.split("rb-footer")[0], "delivery note must not show prices"
preview("delivery_note_de", o)
o = render_fmt("reybill_delivery_note", dn, "en"); must(o, "Delivery Note MAT-DN", "Goods received complete", "Carrier: Spedition Nord GmbH", "Bill to:"); preview("delivery_note_en", o)
o = render_fmt("reybill_delivery_note", Doc(**{**dn.__dict__, "is_return": 1, "name": "MAT-DN-RET-0001"})); must(o, "Rücklieferschein MAT-DN-RET-0001", "zurückgenommen"); assert "rb-sign" not in o

# ---------------- Sales Order ----------------
so = Doc(**{**copy.deepcopy(base), "doctype": "Sales Order", "name": "SO-0001", "transaction_date": "2026-11-28", "delivery_date": "2026-12-01",
	"items": copy.deepcopy(w_items), "advance_paid": 500, "contact_person": "C-2",
	"payment_schedule": [Doc(payment_amount=1289, due_date="2026-12-15", discount=0, discount_date=None), Doc(payment_amount=1289, due_date="2027-01-15", discount=0, discount_date=None)]})
o = render_fmt("reybill_order_confirmation", so)
must(o, "Auftragsbestätigung SO-0001", "Liefertermin</td><td><strong>01.12.2026", "Wir bestätigen Ihren Auftrag", "Sehr geehrte Frau Koch,",
	"<th>Termin</th>", "05.12.2026", "Auftragssumme", "2.578,00", "Bereits erhaltene Anzahlung", "Zahlungsbedingungen:", "1.289,00&nbsp;€ fällig am 15.12.2026",
	"Abweichungen umgehend", "zzgl. USt 19&nbsp;% auf 30,00")
assert "<svg" not in o
preview("order_confirmation_de", o)
o = render_fmt("reybill_order_confirmation", so, "en"); must(o, "Order Confirmation SO-0001", "Order total", "€2,578.00", "due on 15 Dec 2026"); preview("order_confirmation_en", o)

# ---------------- Dunning ----------------
dun = Doc(doctype="Dunning", name="DUNN-12-26-00004", docstatus=1, company="Muster Lebensmittel GmbH", company_address="Muster-Billing",
	customer="CUST-00017", customer_name="Al-Nour Feinkost Großhandel GmbH", customer_address="Kunde-Billing", contact_person="C-1",
	contact_display="Oliver Weiss", posting_date="2026-12-07", currency="EUR", rate_of_interest=12.27, dunning_fee=40.0,
	overdue_payments=[Doc(sales_invoice="ACC-SINV-2026-00030", due_date="2026-11-14", overdue_days="23", outstanding=1840.5, interest=14.2, dunning_level=1),
		Doc(sales_invoice="ACC-SINV-2026-00035", due_date="2026-11-27", overdue_days="10", outstanding=612.0, interest=2.06, dunning_level=2)],
	total_outstanding=2452.5, total_interest=16.26, dunning_amount=56.26, grand_total=2508.76, body_text=None, closing_text=None)
o = render_fmt("reybill_dunning", dun)
must(o, "<h1 class=\"rb-title\">Mahnung", "Fällig am</td><td><strong>14.12.2026", "trotz unserer Zahlungserinnerung", "ACC-SINV-2026-00030", "15.10.2026",
	"14.11.2026", "1.840,50", "Verzugszinsen (12,27&nbsp;% p. a.)", "Mahngebühr", "40,00", "Gesamtbetrag", "2.508,76", "Rechnungsnummern")
dec = qr_of(o); print("dunning QR:", repr(dec))
assert dec.split("\n")[7:] == ["EUR2508.76", "", "", "Mahnung DUNN-12-26-00004 / ACC-SINV-2026-00030, ACC-SINV-2026-00035"], dec
preview("dunning_de", o)
d1 = Doc(**{**dun.__dict__, "overdue_payments": [Doc(**{**dun.overdue_payments[0].__dict__, "dunning_level": 1})], "total_interest": 0, "dunning_fee": 0, "grand_total": 1840.5, "total_outstanding": 1840.5})
o = render_fmt("reybill_dunning", d1); must(o, ">Zahlungserinnerung", "Aufmerksamkeit entgangen"); assert "Verzugszinsen" not in o and "Mahngebühr" not in o
d3 = Doc(**{**dun.__dict__, "overdue_payments": [Doc(**{**dun.overdue_payments[0].__dict__, "dunning_level": 4})]})
o = render_fmt("reybill_dunning", d3, "en"); must(o, ">Final Reminder", "legal action", "Default interest (12.27% p.a.)", "€2,508.76"); preview("dunning_en", o)
o = render_fmt("reybill_dunning", Doc(**{**dun.__dict__, "body_text": "<p>Eigener Text aus dem Mahntyp.</p>"})); must(o, "Eigener Text aus dem Mahntyp."); assert "trotz unserer" not in o

# ---------------- Purchase Order ----------------
po = Doc(doctype="Purchase Order", name="PUR-ORD-2026-00012", docstatus=0, company="Muster Lebensmittel GmbH", supplier="SUP-ES-01",
	supplier_name="Aceites del Sur S.L.", supplier_address="Sup-Spain", contact_person=None, contact_display=None, transaction_date="2026-12-07",
	schedule_date="2026-12-15", shipping_address="Muster-Billing", currency="EUR", items=copy.deepcopy(w_items[:2]), total=2376.0, net_total=2376.0,
	taxes=[], grand_total=2376.0, rounded_total=2376.0, rounding_adjustment=0, disable_rounded_total=0, incoterm="FCA", named_place="Sevilla",
	order_confirmation_no=None, terms=None, payment_schedule=[], tax_category=None)
o = render_fmt("reybill_purchase_order", po)
must(o, "Bestellung PUR-ORD-2026-00012", "ENTWURF", "Aceites del Sur S.L.", "Calle Mayor 4", "SPAIN", "Liefertermin</td><td><strong>15.12.2026",
	"Unsere USt-IdNr.</td><td>DE123456789", "Lieferanschrift:</span> Muster Lebensmittel GmbH, Musterstraße 12", "Ihre Art.-Nr. AS-OLV5",
	"Zolltarif-Nr. 15091020", "Bestellsumme", "2.376,00", "innerhalb von 2 Werktagen", "Lieferbedingung: FCA Sevilla")
assert "<svg" not in o and "Umsatzsteuer</td>" in o
preview("purchase_order_de", o)
o = render_fmt("reybill_purchase_order", Doc(**{**po.__dict__, "supplier": "SUP-CN-01", "supplier_name": "Shanghai Food Trading Co.", "supplier_address": "Sup-China", "currency": "USD"}), "en")
must(o, "Purchase Order PUR-ORD", "Our VAT ID", "Required by", "$2,376.00", "CHINA", "Please confirm this order", "Origin ES"); preview("purchase_order_en", o)
DBT["Company"]["Muster Lebensmittel GmbH"]["tax_id"] = "12/345/67890"
o = render_fmt("reybill_purchase_order", po); must(o, "Lieferant in der EU")
DBT["Company"]["Muster Lebensmittel GmbH"]["tax_id"] = "DE123456789"

# ---------------- Pick List ----------------
DBT["Batch"]["L2390"] = D(expiry_date="2027-02-28")
pl = Doc(doctype="Pick List", name="STO-PICK-2026-00031", docstatus=1, company="Muster Lebensmittel GmbH", purpose="Delivery",
	customer="CUST-00017", customer_name="Al-Nour Feinkost Großhandel GmbH", parent_warehouse="Lager Berlin - MLG", creation="2026-12-07 08:12:00",
	locations=[
		Doc(idx=1, item_code="TAH-1KG", item_name="Tahini 1 kg", warehouse="B-02-1 - MLG", qty=120, uom="Nos", stock_uom="Nos", conversion_factor=1, batch_no=None, serial_and_batch_bundle=None, sales_order="SO-0001"),
		Doc(idx=2, item_code="OLV-5L", item_name="Olivenöl extra vergine 5 l", warehouse="A-01-3 - MLG", qty=40, uom="Carton", stock_uom="Nos", conversion_factor=12, batch_no="L2403", serial_and_batch_bundle=None, sales_order="SO-0001"),
		Doc(idx=3, item_code="OLV-5L", item_name="Olivenöl extra vergine 5 l", warehouse="A-01-4 - MLG", qty=5, uom="Carton", stock_uom="Nos", conversion_factor=12, batch_no=None, serial_and_batch_bundle="SABB-1", sales_order="SO-0001"),
	])
o = render_fmt("reybill_pick_list", pl)
must(o, "Kommissionierliste", "STO-PICK-2026-00031", "07.12.2026", "Lieferung", "SO-0001", "Positionen", "Kommissioniert von", "Kontrolliert von", "31.05.2027", "EAN&nbsp;4001234567890", "à 12 Stk.")
assert o.index("A-01-3") < o.index("A-01-4") < o.index("B-02-1"), "pick list must be sorted by location"
preview("pick_list_de", o)
o = render_fmt("reybill_pick_list", pl, "en"); must(o, "Pick List", "Location", "Picked by", "Delivery", "of 12 pcs"); preview("pick_list_en", o)
print("PHASE 1 OK")

# Submitted payment details survive master edits and disabling (server snapshot contract).
_saved_accounts = copy.deepcopy(DBT["Bank Account"])
_saved_banks = copy.deepcopy(DBT["Bank"])
try:
    for _account in DBT["Bank Account"].values():
        _account["disabled"] = 1
    _frozen = dict(version=1, company=inv.company, bank_account="Hauptkonto - Commerzbank",
                   account_holder="Frozen Holder", bank_name="Frozen Bank",
                   iban="DE89370400440532013000", bic="COBADEFFXXX")
    _doc = Doc(**{**inv.__dict__, "reybill_bank_snapshot": json.dumps(_frozen)})
    _html = render_fmt("reybill_invoice", _doc)
    _payload = qr_of(_html).split("\n")
    assert _payload[4:7] == ["COBADEFFXXX", "Frozen Holder", "DE89370400440532013000"]
    assert "Frozen Bank" in _html
finally:
    DBT["Bank Account"] = _saved_accounts
    DBT["Bank"] = _saved_banks
print("bank snapshot regression OK")
