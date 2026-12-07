"""Company-bound bank selection and immutable submitted-document print details."""

import json

import frappe
from frappe import _

PROTECTED_FIELDS = ("company", "reybill_bank_account", "reybill_bank_snapshot")


def company_bank_account(company, chosen=None):
	accounts = frappe.get_all(
		"Bank Account",
		filters={"company": company, "is_company_account": 1, "disabled": 0},
		fields=["name", "bank", "iban", "is_default"],
		order_by="is_default desc, creation asc, name asc",
	)
	if chosen:
		for account in accounts:
			if account.name == chosen:
				return account
	return next((row for row in accounts if row.is_default or row.iban), None)


def validate_bank_account(doc, method=None):
	if doc.docstatus == 2:
		return
	old = doc.get_doc_before_save()
	if old and old.docstatus == 1:
		protect_bank_snapshot(doc)
		return
	account = company_bank_account(doc.company, doc.get("reybill_bank_account"))
	doc.reybill_bank_account = account.name if account else None
	# The client never supplies the snapshot. Only before_submit creates it.
	doc.reybill_bank_snapshot = None


def freeze_bank_details(doc, method=None):
	account = company_bank_account(doc.company, doc.get("reybill_bank_account"))
	doc.reybill_bank_account = account.name if account else None
	bank = (
		frappe.db.get_value("Bank", account.bank, ["bank_name", "swift_number"], as_dict=True)
		if account
		else None
	)
	doc.reybill_bank_snapshot = json.dumps(
		{
			"version": 1,
			"company": doc.company,
			"bank_account": account.name if account else None,
			"account_holder": frappe.db.get_value("Company", doc.company, "company_name"),
			"bank_name": bank.bank_name if bank else "",
			"iban": ((account.iban if account else "") or "").replace(" ", "").upper(),
			"bic": ((bank.swift_number if bank else "") or "").replace(" ", "").upper(),
		},
		sort_keys=True,
	)


def protect_bank_snapshot(doc, method=None):
	old = doc.get_doc_before_save()
	if old and any(doc.get(field) != old.get(field) for field in PROTECTED_FIELDS):
		frappe.throw(_("Submitted bank details cannot be changed. Create an amendment instead."))
