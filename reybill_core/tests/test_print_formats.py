"""Native print integration; run exclusively with an isolated Bench test site."""

import io
import json
import os
import subprocess
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory

import frappe
from bs4 import BeautifulSoup
from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry
from frappe.custom.doctype.property_setter.property_setter import make_property_setter
from frappe.desk.form.save import savedocs
from frappe.tests import IntegrationTestCase
from frappe.translate import print_language
from frappe.utils import add_days, getdate, nowdate
from pypdf import PdfReader

from reybill_core.print_formats import FORMATS, PRINT_ROOT, install
from reybill_core.print_formats.banking import freeze_bank_details, validate_bank_account


def pdf_payment_codes(pdf):
	"""Decode the actual PDF pages, including renderer scaling and clipping."""
	import cv2
	import zxingcpp

	with TemporaryDirectory(prefix="reybill-print-qr-") as directory:
		root = Path(directory)
		(root / "input.pdf").write_bytes(pdf)
		subprocess.run(
			[
				"gs",
				"-q",
				"-dSAFER",
				"-dBATCH",
				"-dNOPAUSE",
				"-sDEVICE=pnggray",
				"-r200",
				f"-sOutputFile={root}/page-%03d.png",
				str(root / "input.pdf"),
			],
			check=True,
			capture_output=True,
		)
		codes = []
		for path in sorted(root.glob("page-*.png")):
			image = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
			for result in zxingcpp.read_barcodes(image):
				codes.append(result.text.split("\n"))
		return codes


class TestPrintFormats(IntegrationTestCase):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		install()
		frappe.db.set_single_value("Print Settings", "allow_print_for_draft", 1)
		frappe.db.set_single_value("Stock Settings", "enable_serial_and_batch_no_for_item", 1)
		frappe.db.set_single_value("Selling Settings", "allow_multiple_items", 1)
		# A freshly installed site has not run the setup wizard yet. Keep only the
		# reference records needed by these fixtures inside the test transaction.
		for doctype, name, values in (
			("Warehouse Type", "Transit", {}),
			("UOM", "Nos", {"uom_name": "Nos", "must_be_whole_number": 1}),
			("Address Template", "Germany", {"country": "Germany"}),
			("Party Type", "Customer", {"party_type": "Customer", "account_type": "Receivable"}),
			("Party Type", "Supplier", {"party_type": "Supplier", "account_type": "Payable"}),
		):
			if not frappe.db.exists(doctype, name):
				frappe.get_doc({"doctype": doctype, "name": name, **values}).insert()
		for year in (getdate().year, getdate().year + 1):
			if not frappe.db.exists(
				"Fiscal Year",
				{"year_start_date": ["<=", date(year, 1, 1)], "year_end_date": [">=", date(year, 12, 31)]},
			):
				frappe.get_doc(
					{
						"doctype": "Fiscal Year",
						"year": f"_Test Print FY {year}",
						"year_start_date": date(year, 1, 1),
						"year_end_date": date(year, 12, 31),
					}
				).insert()
		cls.company = frappe.get_doc(
			{
				"doctype": "Company",
				"company_name": "_Test Reybill Print Company",
				"abbr": "RPC",
				"country": "Germany",
				"default_currency": "EUR",
				"chart_of_accounts": "Standard",
				"create_chart_of_accounts_based_on": "Standard Template",
				"tax_id": "DE000000000",
				"registration_details": "DEMO — fictional company, not registered\nLegal form: GmbH; registered office: Berlin\nRegister court: Amtsgericht Charlottenburg (DEMO)\nCommercial register: HRB 000000 (DEMO)\nManaging Director: DEMO Test Person\nVAT ID: DE000000000 (DEMO; not a registered tax identity)",
			}
		).insert()
		cls.company_address = frappe.get_doc(
			{
				"doctype": "Address",
				"address_title": cls.company.name,
				"address_type": "Office",
				"address_line1": "Testweg 1",
				"city": "Berlin",
				"pincode": "10115",
				"country": "Germany",
				"is_primary_address": 1,
				"is_your_company_address": 1,
				"links": [{"link_doctype": "Company", "link_name": cls.company.name}],
			}
		).insert()
		for doctype, field, name, parent_field, parent in (
			(
				"Customer Group",
				"customer_group_name",
				"_Test Reybill Print Customers",
				"parent_customer_group",
				"All Customer Groups",
			),
			(
				"Supplier Group",
				"supplier_group_name",
				"_Test Reybill Print Suppliers",
				"parent_supplier_group",
				"All Supplier Groups",
			),
			(
				"Item Group",
				"item_group_name",
				"_Test Reybill Print Items",
				"parent_item_group",
				"All Item Groups",
			),
			(
				"Territory",
				"territory_name",
				"_Test Reybill Print Territory",
				"parent_territory",
				"All Territories",
			),
		):
			if not frappe.db.exists(doctype, parent):
				frappe.get_doc({"doctype": doctype, field: parent, "is_group": 1}).insert()
			frappe.get_doc({"doctype": doctype, field: name, parent_field: parent, "is_group": 0}).insert()
		cls.price_list = frappe.get_doc(
			{
				"doctype": "Price List",
				"price_list_name": "_Test Reybill Print EUR",
				"currency": "EUR",
				"selling": 1,
				"buying": 1,
				"enabled": 1,
			}
		).insert()
		cls.customer = frappe.get_doc(
			{
				"doctype": "Customer",
				"customer_name": "_Test Reybill Print Customer",
				"customer_type": "Company",
				"default_currency": "EUR",
				"customer_group": "_Test Reybill Print Customers",
				"territory": "_Test Reybill Print Territory",
			}
		).insert()
		cls.supplier = frappe.get_doc(
			{
				"doctype": "Supplier",
				"supplier_name": "_Test Reybill Print Supplier",
				"supplier_group": "_Test Reybill Print Suppliers",
				"supplier_type": "Company",
				"default_currency": "EUR",
			}
		).insert()
		cls.customer_address = frappe.get_doc(
			{
				"doctype": "Address",
				"address_title": cls.customer.name,
				"address_type": "Billing",
				"address_line1": "Testweg 2",
				"city": "Berlin",
				"country": "Germany",
				"links": [
					{"link_doctype": "Customer", "link_name": cls.customer.name},
					{"link_doctype": "Supplier", "link_name": cls.supplier.name},
				],
			}
		).insert()
		cls.item = frappe.get_doc(
			{
				"doctype": "Item",
				"item_code": "_Test Reybill Print Item",
				"item_name": "Test product",
				"item_group": "_Test Reybill Print Items",
				"stock_uom": "Nos",
				"is_stock_item": 1,
				"has_batch_no": 1,
				"has_expiry_date": 1,
			}
		).insert()
		cls.batch = frappe.get_doc(
			{
				"doctype": "Batch",
				"batch_id": "_Test Reybill Print Batch",
				"item": cls.item.name,
				"manufacturing_date": nowdate(),
				"expiry_date": add_days(nowdate(), 365),
			}
		).insert()
		cls.bank = frappe.get_doc(
			{"doctype": "Bank", "bank_name": "_Test Reybill Print Bank", "swift_number": "COBADEFFXXX"}
		).insert()
		bank_account = frappe.db.get_value(
			"Account", {"company": cls.company.name, "account_type": "Bank", "is_group": 0}
		)
		if not bank_account:
			parent = frappe.db.get_value(
				"Account", {"company": cls.company.name, "account_name": "Bank Accounts"}
			)
			bank_account = (
				frappe.get_doc(
					{
						"doctype": "Account",
						"account_name": "Test Print Bank",
						"company": cls.company.name,
						"parent_account": parent,
						"account_type": "Bank",
						"account_currency": "EUR",
					}
				)
				.insert()
				.name
			)
		cls.bank_account = frappe.get_doc(
			{
				"doctype": "Bank Account",
				"account_name": "Test Print Operating",
				"bank": cls.bank.name,
				"account": bank_account,
				"company": cls.company.name,
				"is_company_account": 1,
				"is_default": 1,
				"iban": "DE89370400440532013000",
			}
		).insert()
		cls.warehouse = frappe.db.get_value(
			"Warehouse", {"company": cls.company.name, "warehouse_name": "Stores"}
		)
		cls.tax_account = frappe.get_doc(
			{
				"doctype": "Account",
				"account_name": "Test Print VAT",
				"company": cls.company.name,
				"parent_account": frappe.db.get_value(
					"Account", {"company": cls.company.name, "account_name": "Duties and Taxes"}
				),
				"account_type": "Tax",
				"account_currency": "EUR",
			}
		).insert()
		cls.tax_template = frappe.get_doc(
			{
				"doctype": "Sales Taxes and Charges Template",
				"title": "_Test Reybill Print VAT 19",
				"company": cls.company.name,
				"taxes": [
					{
						"charge_type": "On Net Total",
						"account_head": cls.tax_account.name,
						"description": "VAT 19%",
						"rate": 19,
					}
				],
			}
		).insert()

	def setUp(self):
		super().setUp()
		self.point = "reybill_print_case"
		frappe.db.savepoint(self.point)
		self.addCleanup(self.cleanup_case)

	def cleanup_case(self):
		frappe.db.rollback(save_point=self.point)
		for _, doctype, _ in FORMATS:
			frappe.clear_cache(doctype=doctype)

	def invoice(self, lines=1):
		company = self.company
		doc = frappe.get_doc(
			{
				"doctype": "Sales Invoice",
				"company": company.name,
				"customer": self.customer.name,
				"company_address": self.company_address.name,
				"customer_address": self.customer_address.name,
				"posting_date": nowdate(),
				"due_date": add_days(nowdate(), 30),
				"currency": "EUR",
				"selling_price_list": self.price_list.name,
				"price_list_currency": "EUR",
				"plc_conversion_rate": 1,
				"conversion_rate": 1,
				"debit_to": company.default_receivable_account,
				"cost_center": company.cost_center,
				"taxes_and_charges": self.tax_template.name,
				"ignore_pricing_rule": 1,
				"items": [
					{
						"item_code": self.item.name,
						"qty": 1,
						"rate": 100,
						"warehouse": self.warehouse,
						"income_account": company.default_income_account,
						"cost_center": company.cost_center,
					}
					for _ in range(lines)
				],
				"taxes": [
					{
						"charge_type": "On Net Total",
						"account_head": self.tax_account.name,
						"description": "VAT 19%",
						"rate": 19,
					}
				],
			}
		)
		return doc.insert()

	def render(self, doctype, name, fmt, lang="de", pdf=False):
		with print_language(lang):
			result = frappe.get_print(doctype, name, print_format=fmt, as_pdf=pdf)
		if pdf and os.environ.get("REYBILL_PRINT_ARTIFACTS"):
			root = Path(os.environ["REYBILL_PRINT_ARTIFACTS"])
			root.mkdir(parents=True, exist_ok=True)
			index = len(list(root.glob("*.pdf"))) + 1
			(root / f"{index:02d}-{fmt.replace(' ', '_')}-{lang}.pdf").write_bytes(result)
		return result

	def test_install_twice_preserves_timestamps_and_custom_defaults(self):
		custom = frappe.get_doc(
			{
				"doctype": "Print Format",
				"name": "_Test Print Custom Choice",
				"doc_type": "Sales Order",
				"standard": "No",
				"custom_format": 1,
				"print_format_type": "Jinja",
				"html": "{{ doc.name }}",
			}
		).insert()
		make_property_setter(
			"Sales Order", None, "default_print_format", custom.name, "Data", for_doctype=True
		)
		first = {name: frappe.db.get_value("Print Format", name, "modified") for name, _, _ in FORMATS}
		install()
		install()
		self.assertEqual(
			first, {name: frappe.db.get_value("Print Format", name, "modified") for name, _, _ in FORMATS}
		)
		self.assertEqual(frappe.get_meta("Sales Order").default_print_format, custom.name)
		self.assertEqual(frappe.db.count("Print Format", {"name": ["in", list(first)]}), 6)
		for name, _, _ in FORMATS:
			doc = frappe.get_doc("Print Format", name)
			self.assertEqual(doc.css, (PRINT_ROOT / "rb_print.css").read_text())
			self.assertEqual(doc.font, "Inter")
			self.assertEqual(doc.standard, "Yes")

	def test_all_formats_render_native_documents_in_both_languages(self):
		invoice = self.invoice()
		order = frappe.get_doc(
			{
				"doctype": "Sales Order",
				"company": self.company.name,
				"customer": self.customer.name,
				"transaction_date": nowdate(),
				"delivery_date": add_days(nowdate(), 1),
				"order_type": "Sales",
				"currency": "EUR",
				"selling_price_list": self.price_list.name,
				"price_list_currency": "EUR",
				"plc_conversion_rate": 1,
				"company_address": self.company_address.name,
				"customer_address": self.customer_address.name,
				"items": [{"item_code": self.item.name, "qty": 1, "rate": 100, "warehouse": self.warehouse}],
			}
		).insert()
		delivery = frappe.get_doc(
			{
				"doctype": "Delivery Note",
				"company": self.company.name,
				"customer": self.customer.name,
				"posting_date": nowdate(),
				"currency": "EUR",
				"selling_price_list": self.price_list.name,
				"price_list_currency": "EUR",
				"plc_conversion_rate": 1,
				"company_address": self.company_address.name,
				"customer_address": self.customer_address.name,
				"items": [
					{
						"item_code": self.item.name,
						"qty": 1,
						"rate": 100,
						"warehouse": self.warehouse,
						"batch_no": self.batch.name,
					}
				],
			}
		).insert()
		purchase = frappe.get_doc(
			{
				"doctype": "Purchase Order",
				"company": self.company.name,
				"supplier": self.supplier.name,
				"transaction_date": nowdate(),
				"schedule_date": add_days(nowdate(), 1),
				"currency": "EUR",
				"buying_price_list": self.price_list.name,
				"price_list_currency": "EUR",
				"plc_conversion_rate": 1,
				"company_address": self.company_address.name,
				"supplier_address": self.customer_address.name,
				"items": [{"item_code": self.item.name, "qty": 1, "rate": 100, "warehouse": self.warehouse}],
			}
		).insert()
		pick = frappe.get_doc(
			{
				"doctype": "Pick List",
				"company": self.company.name,
				"purpose": "Delivery",
				"pick_manually": 1,
				"locations": [
					{
						"item_code": self.item.name,
						"item_name": self.item.item_name,
						"qty": 1,
						"stock_qty": 1,
						"picked_qty": 0,
						"uom": "Nos",
						"stock_uom": "Nos",
						"conversion_factor": 1,
						"warehouse": self.warehouse,
					}
				],
			}
		).insert()
		invoice.submit()
		invoice.reload()
		schedule = invoice.payment_schedule[0]
		dunning = frappe.get_doc(
			{
				"doctype": "Dunning",
				"company": self.company.name,
				"customer": self.customer.name,
				"posting_date": add_days(nowdate(), 40),
				"currency": "EUR",
				"conversion_rate": 1,
				"rate_of_interest": 0,
				"dunning_fee": 5,
				"income_account": self.company.default_income_account,
				"cost_center": self.company.cost_center,
				"company_address": self.company_address.name,
				"customer_address": self.customer_address.name,
				"overdue_payments": [
					{
						"sales_invoice": invoice.name,
						"payment_schedule": schedule.name,
						"payment_term": schedule.payment_term,
						"mode_of_payment": schedule.mode_of_payment,
						"payment_amount": schedule.payment_amount,
						"invoice_portion": schedule.invoice_portion,
						"due_date": schedule.due_date,
						"outstanding": invoice.outstanding_amount,
					}
				],
			}
		).insert()
		dunning.submit()
		self.assertEqual(json.loads(dunning.reybill_bank_snapshot)["iban"], "DE89370400440532013000")
		docs = {
			"Sales Invoice": invoice,
			"Sales Order": order,
			"Delivery Note": delivery,
			"Purchase Order": purchase,
			"Pick List": pick,
			"Dunning": dunning,
		}
		titles = {
			"Sales Invoice": ("Rechnung", "Invoice"),
			"Sales Order": ("Auftragsbestätigung", "Order Confirmation"),
			"Delivery Note": ("Lieferschein", "Delivery Note"),
			"Purchase Order": ("Bestellung", "Purchase Order"),
			"Pick List": ("Kommissionierliste", "Pick List"),
			"Dunning": ("Zahlungserinnerung", "Payment Reminder"),
		}
		for fmt, doctype, _ in FORMATS:
			for index, lang in enumerate(("de", "en")):
				with self.subTest(format=fmt, language=lang):
					doc = docs[doctype]
					html = self.render(doctype, doc.name, fmt, lang)
					self.assertIn(titles[doctype][index], html)
					self.assertIn(doc.name, html)
					if doctype not in ("Pick List", "Delivery Note"):
						self.assertIn("DE89 3704 0044 0532 0130 00", html)
					pdf = self.render(doctype, doc.name, fmt, lang, pdf=True)
					self.assertTrue(pdf.startswith(b"%PDF-"))
					text = "\n".join(page.extract_text() for page in PdfReader(io.BytesIO(pdf)).pages)
					self.assertIn(doc.name, text)
					self.assertNotIn("№", text)
					fonts = [
						str(font.get_object().get("/BaseFont"))
						for page in PdfReader(io.BytesIO(pdf)).pages
						for font in page["/Resources"]["/Font"].values()
					]
					self.assertTrue(any("Inter" in font for font in fonts), fonts)
					if doctype == "Delivery Note":
						self.assertNotIn("119,00", text)
		self.assertIn("Invoice", self.render("Sales Invoice", invoice.name, "Reybill Invoice", "fr"))

	def test_invoice_defaults_and_bank_snapshot_are_immutable(self):
		doc = self.invoice()
		self.assertEqual(doc.reybill_bank_account, self.bank_account.name)
		doc.reybill_bank_snapshot = '{"iban":"CLIENT-CONTROLLED"}'
		doc.submit()
		snapshot = json.loads(doc.reybill_bank_snapshot)
		self.assertEqual(snapshot["iban"], "DE89370400440532013000")
		bank = frappe.get_doc("Bank Account", self.bank_account.name)
		bank.iban = "DE02120300000000202051"
		bank.disabled = 1
		bank.save()
		bank = frappe.get_doc("Bank", self.bank.name)
		bank.swift_number = "BYLADEM1001"
		bank.save()
		html = self.render("Sales Invoice", doc.name, "Reybill Invoice")
		self.assertIn("DE89 3704 0044 0532 0130 00", html)
		self.assertIn("COBADEFFXXX", html)
		self.assertNotIn("DE02 1203", html)
		doc.reybill_bank_snapshot = "{}"
		with self.assertRaises(frappe.ValidationError):
			doc.save()

	def test_invalid_or_foreign_company_bank_falls_back(self):
		doc = self.invoice()
		doc.reybill_bank_account = "nonexistent-bank"
		validate_bank_account(doc)
		self.assertEqual(doc.reybill_bank_account, self.bank_account.name)
		other_company = frappe.get_doc(
			{
				"doctype": "Company",
				"company_name": "_Test Print Other Company",
				"abbr": "RPO",
				"country": "Germany",
				"default_currency": "EUR",
				"chart_of_accounts": "Standard",
				"create_chart_of_accounts_based_on": "Standard Template",
			}
		).insert()
		parent = frappe.db.get_value(
			"Account", {"company": other_company.name, "account_name": "Bank Accounts"}
		)
		account = frappe.get_doc(
			{
				"doctype": "Account",
				"account_name": "Test Other Bank",
				"company": other_company.name,
				"parent_account": parent,
				"account_type": "Bank",
				"account_currency": "EUR",
			}
		).insert()
		foreign_bank = frappe.get_doc(
			{
				"doctype": "Bank Account",
				"account_name": "Test Foreign Company Bank",
				"bank": self.bank.name,
				"account": account.name,
				"company": other_company.name,
				"is_company_account": 1,
				"iban": "DE02120300000000202051",
			}
		).insert()
		doc.reybill_bank_account = foreign_bank.name
		validate_bank_account(doc)
		self.assertEqual(doc.reybill_bank_account, self.bank_account.name)

	def test_multi_page_footer_and_paid_qr_visibility(self):
		doc = self.invoice(lines=45).submit()
		pdf = self.render("Sales Invoice", doc.name, "Reybill Invoice", pdf=True)
		pages = PdfReader(io.BytesIO(pdf)).pages
		self.assertGreaterEqual(len(pages), 2)
		for page in pages:
			positions = []

			def footer_position(text, cm, tm, font, font_size):
				if "Seite " in text or "Page " in text:
					positions.append(tm[4] * cm[1] + tm[5] * cm[3] + cm[5])

			page.extract_text(visitor_text=footer_position)
			self.assertTrue(positions, "Footer page number is missing")
			self.assertGreaterEqual(min(positions), 10, "Footer page number is clipped")
			text = page.extract_text()
			self.assertIn(self.company.company_name, text)
			self.assertIn(self.company.tax_id, text)
		self.assertIn('<td class="rb-qr">', self.render("Sales Invoice", doc.name, "Reybill Invoice"))
		codes = pdf_payment_codes(pdf)
		self.assertEqual(len(codes), 1)
		self.assertEqual(codes[0][6], "DE89370400440532013000")
		self.assertEqual(codes[0][7], f"EUR{doc.outstanding_amount:.2f}")
		self.assertIn(doc.name, codes[0][10])
		payment = get_payment_entry("Sales Invoice", doc.name, bank_account=self.bank_account.account)
		payment.reference_no = "TEST-PRINT-PAYMENT"
		payment.reference_date = nowdate()
		payment.insert().submit()
		doc.reload()
		self.assertEqual(doc.outstanding_amount, 0)
		html = self.render("Sales Invoice", doc.name, "Reybill Invoice")
		self.assertNotIn('<td class="rb-qr">', html)
		paid_pdf = self.render("Sales Invoice", doc.name, "Reybill Invoice", pdf=True)
		self.assertEqual(pdf_payment_codes(paid_pdf), [])

	def test_native_cancel_cannot_replace_submitted_bank_snapshot(self):
		doc = self.invoice().submit()
		forged = json.loads(doc.as_json())
		forged["reybill_bank_snapshot"] = '{"iban":"FORGED"}'
		expected_status = 2
		try:
			savedocs(json.dumps(forged), "Cancel")
		except frappe.ValidationError as error:
			# Older v16 passes the payload to before_cancel. Current v16 reloads
			# the canonical document, so cancellation succeeds without the forgery.
			self.assertEqual(
				str(error),
				frappe._("Submitted bank details cannot be changed. Create an amendment instead."),
			)
			expected_status = 1
		stored = frappe.get_doc("Sales Invoice", doc.name)
		self.assertEqual(stored.docstatus, expected_status)
		self.assertEqual(stored.company, doc.company)
		self.assertEqual(stored.reybill_bank_account, doc.reybill_bank_account)
		self.assertEqual(stored.reybill_bank_snapshot, doc.reybill_bank_snapshot)

	def test_direct_cancel_rejects_replaced_bank_snapshot(self):
		doc = self.invoice().submit()
		forged = json.loads(doc.as_json())
		forged["reybill_bank_snapshot"] = '{"iban":"FORGED"}'
		with self.assertRaises(frappe.ValidationError) as error:
			frappe.get_doc(forged).cancel()
		self.assertEqual(
			str(error.exception),
			frappe._("Submitted bank details cannot be changed. Create an amendment instead."),
		)
		stored = frappe.get_doc("Sales Invoice", doc.name)
		self.assertEqual(stored.docstatus, 1)
		self.assertEqual(stored.reybill_bank_snapshot, doc.reybill_bank_snapshot)

	def test_no_bank_at_submission_does_not_adopt_a_later_bank(self):
		bank = frappe.get_doc("Bank Account", self.bank_account.name)
		bank.disabled = 1
		bank.save()
		doc = self.invoice().submit()
		self.assertIsNone(json.loads(doc.reybill_bank_snapshot)["bank_account"])
		bank.disabled = 0
		bank.save()
		html = self.render("Sales Invoice", doc.name, "Reybill Invoice")
		self.assertNotIn('<td class="rb-qr">', html)
		self.assertNotIn("DE89 3704 0044 0532 0130 00", html)
