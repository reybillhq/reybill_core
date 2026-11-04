"""CORE-009/010/011 exact identity, native permissions and immutable navigation."""

import json
import unittest
from copy import deepcopy
from unittest.mock import patch

from reybill_core import __version__, hooks
from reybill_core.boot import extend_bootinfo, update_desk_context
from reybill_core.desktop import filter_desktop_launchers
from reybill_core.navigation import (
	filter_navigation,
	filter_sidebar_items,
	filter_workspace_payload,
	get_workspaces,
)

LEGACY = {"name": "CRM", "module": "CRM", "app": "erpnext", "label": "Kundenpflege"}
STANDALONE = {"name": "Frappe CRM", "module": "FCRM", "app": "crm", "label": "CRM"}
LEGACY_ICON = {
	"name": "CRM",
	"app": "erpnext",
	"link_type": "Workspace Sidebar",
	"link_to": "CRM",
	"idx": 6,
	"hidden": 0,
	"parent_icon": "ERPNext",
	"label": "Kundenpflege",
}
STANDALONE_ICON = {
	"name": "Frappe CRM",
	"app": "crm",
	"icon_type": "App",
	"link_type": "External",
	"link": "/crm",
	"logo_url": "/assets/crm/images/logo.svg",
	"hidden": 0,
	"roles": ["Sales User"],
	"label": "Frappe CRM",
}


def payload():
	pages = [deepcopy(LEGACY), deepcopy(STANDALONE), {"name": "Home", "module": "Setup", "app": "erpnext"}]
	return {
		"desktop_icons": [
			deepcopy(LEGACY_ICON),
			deepcopy(STANDALONE_ICON),
			{"app": "frappe", "name": "Framework"},
		],
		"workspaces": {"pages": pages, "has_access": True, "has_create_access": False},
		"allowed_workspaces": pages,
		"workspace_sidebar_item": {
			"crm": {
				"module": "CRM",
				"app": "erpnext",
				"items": [{"link_type": "DocType", "link_to": "Lead"}],
			},
			"frappe crm": {"module": "FCRM", "app": None, "items": [{"link_type": "URL", "url": "/crm"}]},
			"home": {
				"module": "Setup",
				"app": "erpnext",
				"items": [
					{"label": "Translate this", "link_type": "Workspace", "link_to": "CRM"},
					{"label": "CRM", "link_type": "URL", "url": "/crm"},
					{"label": "CRM", "link_type": "DocType", "link_to": "Lead"},
				],
			},
		},
		"module_wise_workspaces": {"CRM": ["CRM"], "FCRM": ["Frappe CRM"], "Setup": ["Home"]},
		"module_app": {"crm": "erpnext", "fcrm": "crm"},
		"app_data": [
			{
				"app_name": "erpnext",
				"modules": ["CRM", "Setup"],
				"workspaces": ["CRM", "Home"],
				"app_route": "/desk/home",
			},
			{
				"app_name": "crm",
				"app_title": "CRM",
				"modules": ["FCRM"],
				"workspaces": ["Frappe CRM"],
				"app_route": "/crm",
			},
		],
		"versions": {"frappe": "16.36.1", "erpnext": "16.37.0", "reybill_core": __version__, "crm": "1.92.0"},
		"notification_settings": {"enabled": True},
		"notification_unread_count": 7,
		"security_warning": "Preserve this",
		"desktop_layout": '  [{"name":"CRM","idx":103}]  ',
	}


class CRMNavigationTest(unittest.TestCase):
	@patch(
		"reybill_core.boot.get_about_data",
		return_value={"applications": [{"title": "Frappe CRM", "version": "1.92.0"}]},
	)
	def test_boot_filters_exact_legacy_navigation_and_preserves_apps_and_notifications(self, _about):
		boot = payload()
		before = deepcopy(boot)
		original = dict(boot)
		extend_bootinfo(boot)
		self.assertEqual(boot["desktop_icons"], before["desktop_icons"][1:])
		self.assertEqual(boot["workspaces"]["pages"], before["workspaces"]["pages"][1:])
		self.assertTrue(boot["workspaces"]["has_access"])
		self.assertFalse(boot["workspaces"]["has_create_access"])
		self.assertNotIn("crm", boot["workspace_sidebar_item"])
		self.assertEqual(
			boot["workspace_sidebar_item"]["frappe crm"], before["workspace_sidebar_item"]["frappe crm"]
		)
		self.assertEqual(
			boot["workspace_sidebar_item"]["home"]["items"],
			before["workspace_sidebar_item"]["home"]["items"][1:],
		)
		self.assertEqual(boot["app_data"][0]["workspaces"], ["Home"])
		self.assertEqual(boot["app_data"][0]["modules"], ["CRM", "Setup"])
		self.assertIs(boot["app_data"][1], original["app_data"][1])
		self.assertEqual(boot["app_data"][1], before["app_data"][1])
		self.assertEqual(boot["module_wise_workspaces"]["CRM"], [])
		self.assertEqual(boot["module_wise_workspaces"]["FCRM"], ["Frappe CRM"])
		self.assertEqual(original, before)
		for key in (
			"versions",
			"module_app",
			"desktop_layout",
			"notification_settings",
			"notification_unread_count",
			"security_warning",
		):
			self.assertEqual(boot[key], before[key])
		self.assertEqual(boot["reybill_branding"]["about"]["applications"][0]["title"], "Frappe CRM")
		first = deepcopy(boot)
		for _ in range(3):
			extend_bootinfo(boot)
			self.assertEqual(boot, first)

	def test_final_context_and_saved_layouts_are_immutable(self):
		original = payload()
		before = deepcopy(original)
		context = {"template": "www/desk.html", "boot": original}
		with patch("reybill_core.boot.get_about_data", return_value={}):
			update_desk_context(context)
		self.assertEqual(original, before)
		self.assertEqual(context["boot"]["desktop_layout"], before["desktop_layout"])
		self.assertEqual(context["boot"]["desktop_icons"][0], STANDALONE_ICON)

	def test_identity_is_not_a_label_position_or_crm_substring(self):
		other_owner = {**LEGACY, "app": "other_app"}
		other_module = {**LEGACY, "module": "FCRM"}
		missing_owner = {k: v for k, v in LEGACY.items() if k != "app"}
		rows = [other_owner, other_module, missing_owner, STANDALONE, {**LEGACY, "name": "Other CRM"}, LEGACY]
		result = filter_workspace_payload({"pages": rows})
		self.assertEqual(result["pages"], rows[:-1])
		icons = [
			LEGACY_ICON,
			STANDALONE_ICON,
			{**LEGACY_ICON, "app": "crm"},
			{**LEGACY_ICON, "app": "other_app"},
			{"name": "Framework", "app": "frappe"},
		]
		for hidden in (0, 1):
			icons[0]["hidden"] = hidden
			saved = json.dumps(icons, indent=2)
			self.assertEqual(filter_desktop_launchers(icons), icons[1:])
			self.assertEqual(json.dumps(icons, indent=2), saved)

	def test_sidebar_references_and_nested_items_preserve_every_other_target(self):
		keep = [
			{"link_type": "URL", "url": "/crm", "label": "CRM"},
			{"link_type": "Dashboard", "link_to": "CRM"},
			{"link_type": "DocType", "link_to": "Lead"},
			{"link_type": "URL", "url": "https://example.com/desk/crm"},
		]
		rows = [
			{"link_type": "Workspace", "link_to": "CRM"},
			{"link_type": "URL", "url": "/desk/crm?view=1"},
			{
				"label": "Folder",
				"nested_items": [*keep, {"link_type": "Workspace Sidebar", "link_to": "CRM"}],
			},
			*keep,
		]
		before = deepcopy(rows)
		filtered = filter_sidebar_items(rows)
		self.assertEqual(filtered[0]["nested_items"], keep)
		self.assertEqual(filtered[1:], keep)
		self.assertEqual(rows, before)

	def test_other_sidebar_owners_and_empty_payload_are_unchanged(self):
		boot = {"workspace_sidebar_item": {"crm": {"module": "CRM", "app": "other_app", "items": []}}}
		before = deepcopy(boot)
		filter_navigation(boot)
		self.assertEqual(boot, before)
		filter_navigation({})
		self.assertEqual(filter_workspace_payload({}), {})

	def test_refresh_delegates_native_permissions_and_preserves_errors(self):
		native = payload()["workspaces"]
		before = deepcopy(native)
		with patch("frappe.desk.desktop.get_workspaces", return_value=native) as method:
			self.assertEqual(get_workspaces()["pages"], native["pages"][1:])
			method.assert_called_once_with()
		self.assertEqual(native, before)
		with patch("frappe.desk.desktop.get_workspaces", side_effect=PermissionError("native denial")):
			with self.assertRaisesRegex(PermissionError, "native denial"):
				get_workspaces()
		self.assertEqual(
			hooks.override_whitelisted_methods["frappe.desk.desktop.get_workspaces"],
			"reybill_core.navigation.get_workspaces",
		)
