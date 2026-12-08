"""CORE-008 native RPC policy and background-check contracts, without site writes."""

import ast
import importlib
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import frappe

from reybill_core import hooks
from reybill_core.update_policy import show_update_popup


class UpdatePolicyTest(unittest.TestCase):
	def test_native_dispatch_uses_only_the_announcements_override(self):
		method = "frappe.utils.change_log.show_update_popup"
		with patch(
			"frappe.get_hooks", return_value={k: [v] for k, v in hooks.override_whitelisted_methods.items()}
		):
			resolved = frappe.override_whitelisted_method(method)
			module, name = resolved.rsplit(".", 1)
			self.assertIs(getattr(importlib.import_module(module), name), show_update_popup)
			for original in (
				"frappe.utils.change_log.check_for_update",
				"frappe.utils.change_log.security_issues_count",
				"frappe.desk.notifications.get_notifications",
				"frappe.utils.change_log.get_versions",
			):
				self.assertEqual(frappe.override_whitelisted_method(original), original)

	def test_fresh_and_existing_sites_get_the_policy_without_configuration_writes(self):
		for existing in (False, True):
			with self.subTest(existing=existing), patch("reybill_core.update_policy.frappe") as framework:
				for _ in range(3):
					self.assertIsNone(show_update_popup())
				# No settings, cache, notifications, user state or migration writes/reads.
				self.assertEqual(framework.mock_calls, [])
		self.assertNotIn("scheduler_events", vars(hooks))

	def test_override_preserves_native_authentication_and_other_message_functions(self):
		self.assertIn(show_update_popup, frappe.whitelisted)
		self.assertNotIn(show_update_popup, frappe.guest_methods)
		msgprint = frappe.msgprint
		throw = frappe.throw
		show_update_popup()
		self.assertIs(frappe.msgprint, msgprint)
		self.assertIs(frappe.throw, throw)

	def test_native_setting_would_disable_the_checker_so_it_is_not_written(self):
		path = Path(__file__).resolve().parents[2] / "frappe/frappe/utils/change_log.py"
		node = next(
			n
			for n in ast.parse(path.read_text()).body
			if isinstance(n, ast.FunctionDef) and n.name == "check_for_update"
		)
		framework = Mock()
		framework._dict = frappe._dict
		framework.is_setup_complete.return_value = True
		versions = Mock(return_value={})
		cache = Mock()
		namespace = {"frappe": framework, "get_versions": versions, "add_message_to_redis": cache}
		exec(compile(ast.Module(body=[node], type_ignores=[]), str(path), "exec"), namespace)
		framework.get_system_settings.return_value = 1
		namespace["check_for_update"]()
		versions.assert_not_called()
		framework.get_system_settings.return_value = 0
		self.assertEqual(namespace["check_for_update"](), {"major": [], "minor": [], "patch": []})
		versions.assert_called_once()
		cache.assert_called_once()
		self.assertNotIn("disable_system_update_notification", hooks.__dict__)

	def test_native_desk_still_calls_the_supported_rpc(self):
		root = Path(__file__).resolve().parents[2] / "frappe/frappe"
		self.assertRegex(
			(root / "public/js/frappe/desk.js").read_text(),
			r'frappe\.xcall\(\s*"frappe\.utils\.change_log\.show_update_popup"'
			r'(?:\s*,\s*undefined\s*,\s*"GET")?\s*\)',
		)
		self.assertIn("frappe.utils.change_log.check_for_update", (root / "hooks.py").read_text())
