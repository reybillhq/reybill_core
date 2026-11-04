"""Native standalone CRM registration/permission recipes against source, not a site."""

import ast
import unittest
from pathlib import Path
from unittest.mock import Mock

ROOT = Path(__file__).resolve().parents[2]


def native_function(path, name, namespace):
	node = next(
		n for n in ast.parse(path.read_text()).body if isinstance(n, ast.FunctionDef) and n.name == name
	)
	node.decorator_list = []
	exec(compile(ast.Module(body=[node], type_ignores=[]), str(path), "exec"), namespace)
	return namespace[name]


def crm_registration():
	names = {
		"app_name",
		"app_title",
		"app_icon_url",
		"app_icon_title",
		"app_icon_route",
		"add_to_apps_screen",
	}
	return {
		n.targets[0].id: ast.literal_eval(n.value)
		for n in ast.parse((ROOT / "crm/crm/hooks.py").read_text()).body
		if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in names
	}


@unittest.skipUnless((ROOT / "crm/crm/hooks.py").is_file(), "Standalone CRM source is optional")
class CRMRegistrationTest(unittest.TestCase):
	def test_native_registration_keeps_original_title_route_logo_and_permission(self):
		registration = crm_registration()
		self.assertEqual(registration["app_name"], "crm")
		self.assertEqual(registration["app_title"], "Frappe CRM")
		entry = registration["add_to_apps_screen"]
		self.assertEqual(
			entry,
			[
				{
					"name": "crm",
					"title": "CRM",
					"route": "/crm",
					"logo": "/assets/crm/images/logo.svg",
					"has_permission": "crm.api.check_app_permission",
				}
			],
		)
		self.assertTrue((ROOT / "crm/crm/public/images/logo.svg").is_file())

	def test_native_launcher_creation_is_idempotent_and_does_not_need_a_core_owned_duplicate(self):
		registration = crm_registration()
		framework = Mock()
		framework.get_installed_apps.return_value = ["crm"]
		framework.get_hooks.side_effect = lambda hook, **_: (
			[registration["app_title"]] if hook == "app_title" else registration[hook]
		)
		framework.db.exists.return_value = False
		created = []
		document = framework.new_doc.return_value
		document.save.side_effect = lambda: created.append(document)
		create = native_function(
			ROOT / "frappe/frappe/desk/doctype/desktop_icon/desktop_icon.py",
			"create_desktop_icons_from_installed_apps",
			{"frappe": framework, "get_app_desktop_icon": lambda app: "Frappe CRM" if created else None},
		)
		for _ in range(3):
			create()
		framework.new_doc.assert_called_once_with("Desktop Icon")
		document.save.assert_called_once()
		self.assertEqual(
			(document.label, document.app, document.link, document.logo_url),
			(
				"Frappe CRM",
				"crm",
				"/crm",
				"/assets/crm/images/logo.svg",
			),
		)

	def test_native_desktop_permission_check_keeps_crm_callback_decision(self):
		registration = crm_registration()
		for allowed in (False, True):
			framework = Mock()
			framework.get_installed_apps.return_value = ["crm"]
			framework.get_hooks.side_effect = lambda hook=None, **_: (
				registration[hook] if hook else {"app_title": [registration["app_title"]]}
			)
			framework.call.return_value = allowed
			check = native_function(
				ROOT / "frappe/frappe/desk/doctype/desktop_icon/desktop_icon.py",
				"check_app_permission",
				{"frappe": framework},
			)
			self.assertIs(check("Frappe CRM", "crm"), allowed)
			framework.call.assert_called_once_with("crm.api.check_app_permission")
