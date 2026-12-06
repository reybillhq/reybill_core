"""Contract for the ReyBill icon system 2026: shipped files, manifest and Desktop Icon map agree."""

import hashlib
import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from reybill_core import __version__
from reybill_core.branding import MODULE_ICONS

PUBLIC = Path(__file__).resolve().parents[1] / "reybill_core" / "public"
ICON_DIR = PUBLIC / "images" / "branding" / "module-icons"
MANIFEST = json.loads((ICON_DIR / "manifest.json").read_text(encoding="utf-8"))
SVG_NS = "{http://www.w3.org/2000/svg}"

# Desktop Icon document name -> icon file, as agreed for the 2026 rollout.
EXPECTED = {
	"Framework": "desk-apps/reybill-work.svg",
	"Frappe CRM": "desk-apps/reybill-crm.svg",
	"CRM": "desk-apps/reybill-crm.svg",
	"Home": "desk-apps/home.svg",
	"Organization": "desk-apps/organization.svg",
	"Accounting": "desk-apps/accounting.svg",
	"Assets": "desk-apps/assets.svg",
	"Buying": "desk-apps/buying.svg",
	"Manufacturing": "desk-apps/manufacturing.svg",
	"Projects": "desk-apps/projects.svg",
	"Quality": "desk-apps/quality.svg",
	"Selling": "desk-apps/selling.svg",
	"Stock": "desk-apps/stock.svg",
	"Support": "desk-apps/support.svg",
	"Subcontracting": "desk-apps/subcontracting.svg",
	"ERPNext Settings": "desk-apps/reybill-settings.svg",
	"E-Invoicing": "desk-apps/reybill-e-invoicing.svg",
	"ERPNext": "reybill-icon-reybill.png",
	"Invoicing": "accounting-workspace/invoicing.svg",
	"Payments": "accounting-workspace/payments.svg",
	"Financial Reports": "accounting-workspace/financial-reports.svg",
	"Accounts Setup": "accounting-workspace/accounts-setup.svg",
	"Taxes": "accounting-workspace/taxes.svg",
	"Banking": "accounting-workspace/banking.svg",
	"Budget": "accounting-workspace/budget.svg",
	"Share Management": "accounting-workspace/share-management.svg",
	"Subscription": "accounting-workspace/subscription.svg",
	"Automation": "reybill-work-workspace/automation.svg",
	"Build": "reybill-work-workspace/build.svg",
	"Data": "reybill-work-workspace/data.svg",
	"Email": "reybill-work-workspace/email.svg",
	"Integrations": "reybill-work-workspace/integrations.svg",
	"Printing": "reybill-work-workspace/printing.svg",
	"System": "reybill-work-workspace/system.svg",
	"Users": "reybill-work-workspace/users.svg",
	"Website": "reybill-work-workspace/website.svg",
}


def icon_path(url):
	return urlsplit(url).path.removeprefix("/assets/reybill_core/images/branding/module-icons/")


class ModuleIconSetTest(unittest.TestCase):
	def test_map_matches_the_agreed_rollout(self):
		self.assertEqual({name: icon_path(url) for name, url in MODULE_ICONS.items()}, EXPECTED)

	def test_every_mapped_icon_is_shipped_and_versioned(self):
		for name, url in MODULE_ICONS.items():
			with self.subTest(name=name):
				self.assertTrue((ICON_DIR / icon_path(url)).is_file(), url)
				query = parse_qs(urlsplit(url).query)
				self.assertEqual(query["v"], [__version__])
				self.assertEqual(len(query["h"][0]), 12)

	def test_manifest_lists_exactly_the_shipped_svgs_with_their_hashes(self):
		shipped = {path.relative_to(ICON_DIR).as_posix() for path in ICON_DIR.glob("*/*.svg")}
		shipped.discard("sprite/reybill-icons.svg")
		listed = {icon["svg"] for icon in MANIFEST["icons"]}
		self.assertEqual(len(listed), 34)
		self.assertEqual(shipped, listed)
		for icon in MANIFEST["icons"]:
			with self.subTest(icon=icon["slug"]):
				digest = hashlib.sha256((ICON_DIR / icon["svg"]).read_bytes()).hexdigest()
				self.assertEqual(digest, icon["sha256"])

	def test_alternative_directions_are_not_shipped(self):
		self.assertFalse(list(ICON_DIR.rglob("*alt*.svg")))
		self.assertFalse((ICON_DIR / "alternatives").exists())

	def test_unlisted_launchers_keep_their_own_icons(self):
		for name in ("ReyBill AI", "Reybill Equipment Tracker", "My Workspaces"):
			self.assertNotIn(name, MODULE_ICONS)

	def test_svgs_are_self_contained_and_ids_do_not_collide(self):
		seen = {}
		for icon in MANIFEST["icons"]:
			root = ET.parse(ICON_DIR / icon["svg"]).getroot()
			self.assertEqual(root.tag, SVG_NS + "svg")
			self.assertEqual(root.get("viewBox"), "0 0 512 512")
			for element in root.iter():
				for attribute, value in element.attrib.items():
					if attribute.endswith("href"):
						self.assertTrue(value.startswith("#"), f"{icon['svg']}: external reference {value}")
				if element.tag == SVG_NS + "script":
					self.fail(f"{icon['svg']} contains a script")
				if "id" in element.attrib:
					self.assertNotIn(element.get("id"), seen, icon["svg"])
					seen[element.get("id")] = icon["svg"]

	def test_sprite_contains_every_icon(self):
		sprite = ET.parse(ICON_DIR / "sprite" / "reybill-icons.svg").getroot()
		symbols = {symbol.get("id") for symbol in sprite.iter(SVG_NS + "symbol")}
		self.assertEqual(symbols, {f"icon-reybill-{icon['slug']}" for icon in MANIFEST["icons"]})


if __name__ == "__main__":
	unittest.main()
