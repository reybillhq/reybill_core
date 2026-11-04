"""Read-only presentation policy for the verified ERPNext legacy CRM navigation."""

import frappe

# Verified against the locked standard definitions and the site's actual records.
# These are internal identities, never translated labels or grid positions.
LEGACY_CRM = {
	"app": "erpnext",
	"module": "CRM",
	"name": "CRM",
	"sidebar_key": "crm",
	"routes": ["/desk/crm", "/app/crm"],
}


def is_legacy_workspace(page):
	return all(page.get(key) == LEGACY_CRM[key] for key in ("app", "module", "name"))


def _filter(rows, exclude):
	if not isinstance(rows, list):
		return rows
	filtered = [row for row in rows if not exclude(row)]
	return filtered if len(filtered) != len(rows) else rows


def filter_workspace_payload(payload):
	"""Preserve native permission flags and every unrelated workspace field."""
	pages = payload.get("pages")
	filtered = _filter(pages, is_legacy_workspace)
	return {**payload, "pages": filtered} if filtered is not pages else payload


def is_legacy_link(item):
	if item.get("link_type") in ("Workspace", "Workspace Sidebar"):
		return item.get("link_to") == LEGACY_CRM["name"]
	# Only relative links to the verified legacy workspace, never standalone /crm.
	url = item.get("url") or ""
	return url.split("?", 1)[0].split("#", 1)[0] in LEGACY_CRM["routes"]


def filter_sidebar_items(items):
	if not isinstance(items, list):
		return items
	filtered = []
	for item in items:
		if is_legacy_link(item):
			continue
		nested = item.get("nested_items")
		children = filter_sidebar_items(nested)
		filtered.append({**item, "nested_items": children} if children is not nested else item)
	changed = len(filtered) != len(items) or any(a is not b for a, b in zip(filtered, items, strict=False))
	return filtered if changed else items


def filter_sidebar_payload(sidebars):
	filtered = {}
	for key, sidebar in sidebars.items():
		if key == LEGACY_CRM["sidebar_key"] and all(
			sidebar.get(field) == LEGACY_CRM[field] for field in ("app", "module")
		):
			continue
		items = sidebar.get("items")
		visible = filter_sidebar_items(items)
		filtered[key] = {**sidebar, "items": visible} if visible is not items else sidebar
	return filtered if filtered != sidebars else sidebars


def filter_navigation(bootinfo):
	"""Replace only navigation containers; never touch records, roles or layouts."""
	if "workspaces" in bootinfo:
		bootinfo["workspaces"] = filter_workspace_payload(bootinfo["workspaces"])
	if "allowed_workspaces" in bootinfo:
		bootinfo["allowed_workspaces"] = _filter(bootinfo["allowed_workspaces"], is_legacy_workspace)
	if "workspace_sidebar_item" in bootinfo:
		bootinfo["workspace_sidebar_item"] = filter_sidebar_payload(bootinfo["workspace_sidebar_item"])
	if "module_wise_workspaces" in bootinfo:
		bootinfo["module_wise_workspaces"] = {
			module: _filter(names, lambda name: name == LEGACY_CRM["name"])
			for module, names in bootinfo["module_wise_workspaces"].items()
		}
	if "app_data" in bootinfo:
		apps = []
		for app in bootinfo["app_data"]:
			workspaces = app.get("workspaces")
			visible = (
				_filter(workspaces, lambda name: name == LEGACY_CRM["name"])
				if app.get("app_name") == LEGACY_CRM["app"]
				else workspaces
			)
			apps.append({**app, "workspaces": visible} if visible is not workspaces else app)
		if any(a is not b for a, b in zip(apps, bootinfo["app_data"], strict=True)):
			bootinfo["app_data"] = apps


@frappe.whitelist()
def get_workspaces():
	"""Filter the native refresh response after its own permissions are evaluated."""
	from frappe.desk.desktop import get_workspaces as native_get_workspaces

	return filter_workspace_payload(native_get_workspaces())
