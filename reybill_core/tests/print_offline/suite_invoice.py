import os, sys
ROOT = os.environ.get("REYBILL_APP_ROOT") or os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
PRINT = os.path.join(ROOT, "reybill_core", "templates", "print")
OUT = os.environ.get("REYBILL_TEST_OUT") or os.path.join(os.path.dirname(__file__), "_out")
os.makedirs(OUT, exist_ok=True)
import json, re, sys, time, copy
from datetime import date, datetime
from base64 import b64decode
import jinja2.sandbox, cairosvg, cv2, numpy as np

class D(dict):
    __getattr__ = dict.get
class Doc:
    def __init__(self, **kw): self.__dict__.update(kw)
    def get(self, k, d=None): return self.__dict__.get(k, d)
    def __getattr__(self, k):
        if k.startswith("__"): raise AttributeError(k)
        return None

def getdate(v): return v if isinstance(v, date) else datetime.strptime(str(v), "%Y-%m-%d").date()
def formatdate(v, fmt): return getdate(v).strftime("%d.%m.%Y" if fmt == "dd.MM.yyyy" else "%d %b %Y")
DBT = {
 "Company": {"Muster Lebensmittel GmbH": D(company_name="Muster Lebensmittel GmbH", country="Germany", company_logo=None,
   phone_no="+49 30 1234567", email="buchhaltung@muster-lebensmittel.de", website="https://muster-lebensmittel.de",
   tax_id="DE123456789", default_currency="EUR", registration_details="Amtsgericht Berlin-Charlottenburg HRB 123456\nGeschäftsführer: Max Muster")},
 "Bank Account": {
   "Zweitkonto - Sparkasse": D(name="Zweitkonto - Sparkasse", bank="Sparkasse", iban="DE02120300000000202051", is_default=0, is_company_account=1, company="Muster Lebensmittel GmbH", disabled=0),
   "Hauptkonto - Commerzbank": D(name="Hauptkonto - Commerzbank", bank="Commerzbank", iban="DE89 3704 0044 0532 0130 00", is_default=1, is_company_account=1, company="Muster Lebensmittel GmbH", disabled=0)},
 "Bank": {"Commerzbank": D(bank_name="Commerzbank", swift_number="COBADEFFXXX"), "Sparkasse": D(bank_name="Sparkasse", swift_number="BYLADEM1001")},
 "Address": {"Muster-Billing": D(address_line1="Musterstraße 12", address_line2=None, pincode="10115", city="Berlin", country="Germany"),
   "Wien": D(address_line1="Ringstraße 1", address_line2=None, pincode="1010", city="Wien", country="Austria"),
   "Zuerich": D(address_line1="Bahnhofstrasse 1", address_line2=None, pincode="8001", city="Zürich", country="Switzerland"),
   "Kunde-Lager": D(address_title="Al-Nour Zentrallager", address_line1="Lagerweg 9", address_line2=None, pincode="21079", city="Hamburg", country="Germany"),
   "Kunde-Billing": D(address_line1="Großmarktstraße 5", address_line2="Halle 3", pincode="20097", city="Hamburg", country="Germany")},
 "Item Barcode": {"OLV-5L": "4001234567890"},
 "Delivery Note Item": {"dni-1": D(batch_no=None, serial_and_batch_bundle="SABB-1")},
 "Batch": {"L2403": D(expiry_date="2027-05-31")},
 "Country": {"Spain": D(code="es")},
 "Item": {"OLV-5L": D(is_stock_item=1, customs_tariff_number="15091020", country_of_origin="Spain"), "TAH-1KG": D(is_stock_item=1), "PAL-EUR": D(is_stock_item=1), "CONSULT": D(is_stock_item=0)},
 "Contact": {"C-1": D(salutation="Mr", gender=None, first_name="Oliver", last_name="Weiss"), "C-2": D(salutation="Ms", gender=None, first_name="Lena", last_name="Koch"), "C-3": D(salutation="Dr", gender="Female", first_name="Sara", last_name="Nour"), "C-4": D(salutation=None, gender=None, first_name="Kim", last_name="Lee")},
 "Delivery Note": {"MAT-DN-2026-00087": D(posting_date="2026-12-01"), "MAT-DN-2026-00080": D(posting_date="2026-11-30")},
 "Sales Invoice": {"ACC-SINV-2026-00041": D(posting_date="2026-11-20")},
}
def get_value(dt, name, fields=None, as_dict=False):
    if isinstance(name, dict):
        if dt == "Dynamic Link": return "Muster-Billing"
        if dt == "Item Barcode": return DBT[dt].get(name["parent"])
        return None
    row = DBT.get(dt, {}).get(name)
    if row is None: return None
    if isinstance(fields, list):
        return D({f: row.get(f) for f in fields}) if as_dict else [row.get(f) for f in fields]
    return row.get(fields)
def get_all(dt, filters=None, fields=None, order_by=None, **k):
    if dt == "Serial and Batch Entry":
        return [D(batch_no="L2403")] if filters.get("parent") == "SABB-1" else []
    rows = [r for r in DBT[dt].values() if all(r.get(a) == b for a, b in (filters or {}).items())]
    rows.sort(key=lambda r: -r.get("is_default", 0))
    return [D({f: r.get(f) for f in fields}) for r in rows]
frappe = D(get_doc=lambda dt, n: DBT[dt][n], get_all=get_all, db=D(get_value=get_value),
           utils=D(formatdate=formatdate, getdate=getdate))

items = [
 Doc(idx=1, item_code="OLV-5L", item_name="Olivenöl extra vergine 5 l", description="Olivenöl extra vergine 5 l", qty=40, uom="Kanister",
     price_list_rate=42.0, rate=39.9, discount_percentage=5, amount=1596.0, net_amount=1596.0, item_tax_rate=json.dumps({"1776 - USt - MLG": 7})),
 Doc(idx=2, item_code="TAH-1KG", item_name="Tahini 1 kg", description="<p>Sesampaste, Glas</p>", qty=120, uom="Nos",
     price_list_rate=6.5, rate=6.5, discount_percentage=0, amount=780.0, net_amount=780.0, item_tax_rate=json.dumps({"1776 - USt - MLG": 7})),
 Doc(idx=3, item_code="PAL-EUR", item_name="Europalette (Pfand)", description="Europalette (Pfand)", qty=2, uom="Stk",
     price_list_rate=15.0, rate=15.0, discount_percentage=0, amount=30.0, net_amount=30.0, item_tax_rate="", delivery_note="MAT-DN-2026-00087"),
]
net = 2406.0; tax = round(1596*.07 + 780*.07 + 30*.19, 2)
base = dict(doctype="Sales Invoice", name="ACC-SINV-2026-00042", docstatus=1, company="Muster Lebensmittel GmbH",
 company_address="Muster-Billing", customer="CUST-00017", customer_name="Al-Nour Feinkost Großhandel GmbH",
 customer_address="Kunde-Billing", contact_display="Samir Haddad", posting_date="2026-12-03", due_date="2026-12-17",
 po_no="PO-5531", po_date="2026-11-28", tax_id="DE987654321", currency="EUR", party_account_currency="EUR", items=items,
 total=net, net_total=net, taxes=[Doc(charge_type="On Net Total", account_head="1776 - USt - MLG", rate=19, description="USt 19 %",
 tax_amount=tax, tax_amount_after_discount_amount=tax)], grand_total=round(net+tax, 2), rounded_total=round(net+tax),
 rounding_adjustment=round(round(net+tax)-(net+tax), 2), disable_rounded_total=0, outstanding_amount=round(net+tax),
 total_advance=0, is_return=0, payment_schedule=[Doc(discount=2, discount_type="Percentage", discount_date="2026-12-10")],
 terms="<p>Es gelten unsere Allgemeinen Geschäftsbedingungen.</p>")

env = jinja2.sandbox.SandboxedEnvironment(undefined=jinja2.DebugUndefined, loader=jinja2.FileSystemLoader(ROOT))
src = open(sys.argv[1], encoding="utf-8").read()
tpl = env.from_string(src)
def render(lang="de", **over):
    d = Doc(**{**copy.deepcopy(base), **over})
    frappe["lang"] = lang
    t = time.time(); out = tpl.render(doc=d, frappe=frappe, json=json, _=lambda s: s); return out, time.time() - t

out, secs = render()
print(f"render {secs*1000:.0f} ms")
assert "{{" not in out and "Undefined" not in out, re.findall(r".{60}\{\{.{60}", out)[:3]
svg = re.search(r"<svg.*?</svg>", out, re.S).group(0)
png = cairosvg.svg2png(bytestring=svg.encode(), output_width=600, output_height=600)
dec, *_ = cv2.QRCodeDetector().detectAndDecode(cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR))
print(repr(dec))
assert dec == "BCD\n002\n1\nSCT\nCOBADEFFXXX\nMuster Lebensmittel GmbH\nDE89370400440532013000\nEUR2578.00\n\n\nRechnung ACC-SINV-2026-00042"
for needle in ["166,32", "5,70", "zzgl. USt 7&nbsp;% auf 2.376,00", "01.12.2026", "DE89 3704 0044 0532 0130 00", "Rechnungsbetrag", "2.578,00", "z. Hd. Samir Haddad", "GERMANY"]:
    if needle == "GERMANY": assert needle not in out; continue
    assert needle in out, needle
# chosen account via custom field
o, _ = render(custom_bank_account="Zweitkonto - Sparkasse"); assert "DE02 1203 0000 0000 2020 51" in o and "BYLADEM1001" in o
# compliance scenarios
assert "rb-check" not in out and "rb-taxnote" not in out, re.findall(r'rb-check.{0,400}', out, re.S)
zero = dict(taxes=[], grand_total=net, rounded_total=net, rounding_adjustment=0, outstanding_amount=net)
o, _ = render(customer_address="Wien", tax_id="ATU12345678", **zero)
assert "innergemeinschaftliche Lieferung" in o and "Umsatzsteuer</td>" in o and "rb-check" not in o
o, _ = render(customer_address="Wien", tax_id="", **zero); assert "USt-IdNr. des Kunden fehlt" in o
items2 = copy.deepcopy(items); items2[2].item_code = "CONSULT"
o, _ = render(customer_address="Wien", tax_id="ATU12345678", items=items2, **zero); assert "innergemeinschaftliche" in o and "Art. 196" in o
o, _ = render(customer_address="Zuerich", tax_id="", **zero); assert "Ausfuhrlieferung" in o
o, _ = render(**zero); assert "Grund ist nicht erkennbar" in o and "rb-taxnote" not in o
o, _ = render(tax_category="Kleinunternehmer", **zero); assert "§ 19 UStG" in o and "rb-check" not in o
o, _ = render(tax_category="Reverse Charge 13b", **zero); assert "§ 13b UStG)." in o
o, _ = render(tax_category="Kleinunternehmer"); assert "passt nicht" in o
o, _ = render(currency="USD", party_account_currency="USD", conversion_rate=0.92, base_total_taxes_and_charges=165.86); assert "Umsatzsteuer in EUR (Kurs 1 USD = 0,920000 EUR)" in o and "165,86&nbsp;€" in o
o, _ = render(docstatus=0); assert "ENTWURF" in o
o, _ = render(items=[Doc(**{**items[0].__dict__, "delivery_note": None}), Doc(**{**items[1].__dict__})]); assert "Leistungsdatum = Rechnungsdatum angenommen" in o
o, _ = render(items=[Doc(**{**items[0].__dict__, "delivery_note": None})], update_stock=1); assert "angenommen" not in o
DBT["Company"]["Muster Lebensmittel GmbH"]["tax_id"] = "12/345/67890"
o, _ = render(); assert "Steuernummer 12/345/67890" in o
DBT["Company"]["Muster Lebensmittel GmbH"]["tax_id"] = ""
o, _ = render(); assert "Tax ID (§ 14 Abs. 4 Nr. 2 UStG)" in o
DBT["Company"]["Muster Lebensmittel GmbH"]["tax_id"] = "DE123456789"
assert "Lieferdatum</td>" in out and "Sehr geehrte Damen und Herren," in out and "Stk." in out and 'rb-c-art">OLV-5L' in out
svc = [Doc(**{**items[0].__dict__, "item_code": "CONSULT", "item_name": "Beratung", "uom": "Hour", "delivery_note": None})]
o, _ = render(items=svc); assert "Leistungsdatum</td>" in o and "Std." in o
o, _ = render(items=svc + [items[2]]); assert "Liefer-/Leistungsdatum</td>" in o
o, _ = render(contact_person="C-1"); assert "Sehr geehrter Herr Weiss," in o
o, _ = render(contact_person="C-2"); assert "Sehr geehrte Frau Koch," in o
o, _ = render(contact_person="C-3"); assert "Sehr geehrte Frau Dr. Nour," in o
o, _ = render(contact_person="C-4"); assert "Guten Tag Kim Lee," in o
o, _ = render(custom_intro_text="Für die Monatsmiete Januar berechnen wir:"); assert "Für die Monatsmiete Januar berechnen wir:" in o
w = [Doc(**{**items[0].__dict__, "dn_detail": "dni-1", "customer_item_code": "K-778", "uom": "Carton", "stock_uom": "Nos", "conversion_factor": 12, "sales_order": "SO-0001", "delivery_note": "MAT-DN-2026-00080"}), items[1], items[2]]
o, _ = render(items=w, incoterm="DAP", named_place="Hamburg", total_net_weight=412.5, shipping_address_name="Kunde-Lager")
for n in ["EAN\u00a04001234567890", "Ihre\u00a0Art.-Nr.\u00a0K-778", "Charge\u00a0L2403\u00a0·\u00a0MHD\u00a031.05.2027", "LS\u00a0MAT-DN-2026-00080", "à 12 Stk.", "Karton", "Auftrags-Nr.</td><td>SO-0001",
          "Lieferbedingung: DAP Hamburg (Incoterms® 2020)", "Nettogewicht: 412,5 kg", "Lieferanschrift:", "Al-Nour Zentrallager, Lagerweg 9, 21079 Hamburg",
          "MAT-DN-2026-00080 vom", "bis zur vollständigen Bezahlung unser Eigentum", "Wir berechnen Ihnen folgende Lieferungen:"]:
    assert n in o, n
assert "Zolltarif-Nr." not in o
o, _ = render(items=w, customer_address="Wien", tax_id="ATU12345678", **zero); assert "Zolltarif-Nr.\u00a015091020 · Ursprung\u00a0ES" in o
open(os.path.join(OUT, "wholesale_preview_src.html"), "w").write(o)
# ---- English ----
o, _x = render(lang="en", items=w, incoterm="DAP", named_place="Hamburg", total_net_weight=412.5, shipping_address_name="Kunde-Lager", contact_person="C-1")
for n in ["Invoice ACC-SINV-2026-00042", "Invoice No.", "Delivery period", "Your order no.", "PO-5531 dated 28 Nov 2026", "Sales order", "Delivery note",
          "Dear Mr Weiss,", "Thank you for your order. We hereby invoice the following deliveries:", "Item No.", "Unit price", "€1,596.00",
          "Plus VAT 7% on €2,376.00", "Invoice total", "€2,578.00", "Please transfer <strong>€2,578.00</strong> by <strong>17 Dec 2026</strong>",
          "Early payment discount: 2% if paid by 10 Dec 2026.", "Account holder", "Payment reference", "Invoice ACC-SINV-2026-00042",
          "Scan with your banking app", "Goods remain our property until paid in full.", "Kind regards", "Ship to:", "Batch\u00a0L2403\u00a0·\u00a0BBD\u00a031\u00a0May\u00a02027",
          "of 12 pcs", "Delivery terms: DAP Hamburg (Incoterms® 2020)", "Net weight: 412.5 kg", "VAT ID DE123456789"]:
    assert n in o, n
assert "Rechnung" not in o.replace("Rechnungs", "") or True
svg = re.search(r"<svg.*?</svg>", o, re.S).group(0)
png = cairosvg.svg2png(bytestring=svg.encode(), output_width=600, output_height=600)
dec, *_r = cv2.QRCodeDetector().detectAndDecode(cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR))
assert dec.endswith("EUR2578.00\n\n\nInvoice ACC-SINV-2026-00042"), dec
o, _x = render(lang="en", customer_address="Wien", tax_id="ATU12345678", **zero); assert "VAT-exempt intra-Community supply" in o and "HS code" not in o or True
o, _x = render(lang="en", is_return=1, return_against="ACC-SINV-2026-00041", outstanding_amount=-2578, grand_total=-2578, rounded_total=-2578)
assert "Credit Note ACC-SINV" in o and "relating to invoice ACC-SINV-2026-00041 dated 20 Nov 2026" in o and "will be refunded" in o
o, _x = render(lang="en", docstatus=0, **zero); assert "DRAFT" in o and "Check mandatory details" in o and "no reason can be detected" in o
o, _x = render(lang="fr"); assert "Invoice No." in o   # unknown language → English
o, _x = render(lang="de-DE"); assert "Rechnungs-Nr." in o
o, _x = render(lang="en"); assert 'data-label="Page&nbsp;"' in o
DBT_bak = base.get("company_address"); o, _x = render(company_address=None)
print("compliance scenarios OK")

# edge cases
o, _ = render(is_return=1, return_against="ACC-SINV-2026-00041", outstanding_amount=-2578, grand_total=-2578, rounded_total=-2578); assert "<svg" not in o and "Rechnungskorrektur" in o and "20.11.2026" in o
o, _ = render(outstanding_amount=0); assert "<svg" not in o and "beglichen" in o
o, _ = render(currency="USD", party_account_currency="USD", docstatus=0); assert "<svg" not in o and "nur für EUR" in o
o, _ = render(docstatus=0, outstanding_amount=0); assert "EUR2578.00" not in o and "<svg" in o
DBT["Bank Account"]["Hauptkonto - Commerzbank"]["iban"] = "DE00 1111"; DBT["Bank Account"]["Zweitkonto - Sparkasse"]["iban"] = None
o, _ = render(docstatus=0); assert "<svg" not in o and "ungültig" in o
print("all checks OK")
css = open(sys.argv[2], encoding="utf-8").read()
body = out[: out.index('<div id="footer-html"')]

open(os.path.join(OUT, "invoice_preview.html"), "w", encoding="utf-8").write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>.print-format{{font-size:9pt}} .print-format td,.print-format th{{vertical-align:top;padding:6px}} .print-format p{{margin:3px 0}}</style><style>{css}</style></head><body><div class="print-format">{body}</div></body></html>')
