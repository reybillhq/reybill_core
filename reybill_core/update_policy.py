"""Managed Desk update announcements; leave native release/security checks running."""

import frappe


@frappe.whitelist()
def show_update_popup():
	"""Replace only the native Desk announcement RPC, not its background checker.

	Frappe's disable_system_update_notification setting also exits check_for_update.
	Keep that setting, scheduler, release metadata and unrelated messages untouched.
	"""
	return None
