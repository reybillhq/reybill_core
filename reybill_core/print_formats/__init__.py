"""Install the Reybill print formats through native document and customization APIs."""

from contextlib import contextmanager
from pathlib import Path

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields
from frappe.custom.doctype.property_setter.property_setter import make_property_setter

FORMATS = (
	("Reybill Invoice", "Sales Invoice", "reybill_invoice.html"),
	("Reybill Order Confirmation", "Sales Order", "reybill_order_confirmation.html"),
	("Reybill Delivery Note", "Delivery Note", "reybill_delivery_note.html"),
	("Reybill Dunning", "Dunning", "reybill_dunning.html"),
	("Reybill Purchase Order", "Purchase Order", "reybill_purchase_order.html"),
	("Reybill Pick List", "Pick List", "reybill_pick_list.html"),
)
PRINT_ROOT = Path(__file__).resolve().parents[1] / "templates" / "print"


@contextmanager
def installation_context():
	"""Use v16's standard-format install guard; suppress developer-mode JSON exports."""
	previous = {key: (key in frappe.flags, frappe.flags.get(key)) for key in ("in_install", "in_import")}
	frappe.flags.in_install = True
	frappe.flags.in_import = True
	try:
		yield
	finally:
		for key, (present, value) in previous.items():
			if present:
				frappe.flags[key] = value
			else:
				frappe.flags.pop(key, None)


def sync_print_formats():
	css = (PRINT_ROOT / "rb_print.css").read_text(encoding="utf-8")
	# Preserve the existing module's technical identity on upgraded installations.
	module = frappe.db.get_value("Module Def", {"app_name": "reybill_core"}, "name")
	if not module:
		frappe.throw(frappe._("The Reybill Core module is not installed."))
	changed = []
	with installation_context():
		for name, doctype, template in FORMATS:
			values = {
				"doc_type": doctype,
				"module": module,
				"standard": "Yes",
				"custom_format": 1,
				"print_format_type": "Jinja",
				"print_format_for": "DocType",
				"pdf_generator": "wkhtmltopdf",
				"font": "Inter",  # v16 field labelled Google Font.
				"page_number": "Hide",
				"default_print_language": None,
				"disabled": 0,
				"html": '{% include "reybill_core/templates/print/formats/' + template + '" %}',
				"css": css,
			}
			if frappe.db.exists("Print Format", name):
				doc = frappe.get_doc("Print Format", name)
				if all(doc.get(key) == value for key, value in values.items()):
					continue
				doc.update(values)
				doc.save()
			else:
				frappe.get_doc({"doctype": "Print Format", "name": name, **values}).insert()
			changed.append(name)
	return changed


def create_print_fields():
	fields = {}
	for doctype in ("Sales Invoice", "Sales Order", "Dunning"):
		anchor = "dunning_fee" if doctype == "Dunning" else "payment_terms_template"
		fields[doctype] = [
			{
				"fieldname": "reybill_bank_account",
				"label": "Bank Account",
				"fieldtype": "Link",
				"options": "Bank Account",
				"insert_after": anchor,
				"no_copy": 1,
				"print_hide": 1,
				"module": frappe.db.get_value("Module Def", {"app_name": "reybill_core"}, "name"),
			}
		]
		if doctype != "Sales Order":
			fields[doctype].append(
				{
					"fieldname": "reybill_bank_snapshot",
					"label": "Printed Bank Details",
					"fieldtype": "Long Text",
					"insert_after": "reybill_bank_account",
					"hidden": 1,
					"read_only": 1,
					"no_copy": 1,
					"print_hide": 1,
				}
			)
	fields["Sales Invoice"].append(
		{
			"fieldname": "reybill_intro_text",
			"label": "Intro Text",
			"fieldtype": "Small Text",
			"insert_after": "reybill_bank_snapshot",
			"print_hide": 1,
		}
	)
	create_custom_fields(fields, update=True)


def set_default_print_formats():
	owned = {row[0] for row in FORMATS}
	changed = []
	for name, doctype, _ in FORMATS:
		current = frappe.get_meta(doctype).default_print_format
		if current == name or current not in (None, "", "Standard", *owned):
			continue
		make_property_setter(doctype, None, "default_print_format", name, "Data", for_doctype=True)
		changed.append(doctype)
	return changed


def install():
	formats = sync_print_formats()
	create_print_fields()
	defaults = set_default_print_formats()
	if formats or defaults:
		frappe.logger("reybill_core").info("Print format sync: formats=%s defaults=%s", formats, defaults)
	return {"formats": formats, "defaults": defaults}
