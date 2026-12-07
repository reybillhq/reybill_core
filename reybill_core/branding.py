"""Customer-facing naming configuration; never use these values as identifiers."""

from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode

from reybill_core import __version__


def branding_asset_url(path):
	"""Stable, cacheable app-owned URL; releases and changed bytes both invalidate it."""
	asset = Path(__file__).parent / "public" / path
	parameters = {"v": __version__}
	try:
		parameters["h"] = sha256(asset.read_bytes()).hexdigest()[:12]
	except OSError:
		# An unavailable display asset must not break authentication or Desk boot.
		# Keep the owned URL and release version; never substitute vendor artwork.
		pass
	query = urlencode(parameters)
	return f"/assets/reybill_core/{path}?{query}"


SUPPORT_URL = "https://reybill.com"
ABOUT_ACTION = "reybill.about.show()"
PRODUCT_NAME = "ReyBill"
LOGIN_TITLE = "Login - ReyBill"
ABOUT_COMPANY_NAME = "ReyBill Technologies Ltd"

LOGOS = {
	"light": branding_asset_url("images/branding/reybill-logo-black.svg"),
	"dark": branding_asset_url("images/branding/reybill-logo-white.svg"),
}

FAVICON = branding_asset_url("images/branding/reybill-icon-black.png")
SPLASH_ANIMATION = branding_asset_url("animations/Splash_color_logo_gradient_loop.svg")
SPLASH_FALLBACK = LOGOS["light"]

# Only display settings: never use these values as technical app identifiers.
WEBSITE_BRANDING = {
	"app_name": PRODUCT_NAME,
	"app_logo": LOGOS["light"],
	"favicon": FAVICON,
	"splash_image": SPLASH_FALLBACK,
}
SYSTEM_BRANDING = {"app_name": PRODUCT_NAME}

# Native Desktop Icon names, never customer-facing translations or routes.
EXCLUDED_DESKTOP_LAUNCHERS = (
	("reybill_core", "ReyBill Core"),
	("reybill_core", "Reybill Core"),
	("erpnext", "CRM"),
)

DESKTOP_ORDER = (
	"Framework",
	"Home",
	"Organization",
	"Accounting",
	"Assets",
	"Buying",
	"CRM",
	"Manufacturing",
	"Projects",
	"Quality",
	"Selling",
	"Stock",
	"Support",
	"Subcontracting",
	"ERPNext Settings",
)
REYBILL_DESKTOP_ICON = branding_asset_url("images/branding/Reybill_desk_icon.png")

MODULE_ICON_DIR = "images/branding/module-icons"


def module_icon(path):
	"""Versioned URL of an approved module icon (2026 set: SVG; legacy launcher: PNG)."""
	return branding_asset_url(f"{MODULE_ICON_DIR}/{path}")


# Original Desktop Icon document names; never translated labels or saved-layout data.
# Artwork: ReyBill icon system 2026 (see docs/REYBILL_MODULE_ICONS.md and
# public/images/branding/module-icons/manifest.json). Launchers that are not listed keep
# their own icon: ReyBill AI, Reybill Equipment Tracker (Rental) and My Workspaces.
MODULE_ICONS = {
	# Desk apps
	"Framework": module_icon("desk-apps/reybill-work.svg"),
	"Frappe CRM": module_icon("desk-apps/reybill-crm.svg"),
	"CRM": module_icon("desk-apps/reybill-crm.svg"),
	"Home": module_icon("desk-apps/home.svg"),
	"Organization": module_icon("desk-apps/organization.svg"),
	"Accounting": module_icon("desk-apps/accounting.svg"),
	"Assets": module_icon("desk-apps/assets.svg"),
	"Buying": module_icon("desk-apps/buying.svg"),
	"Manufacturing": module_icon("desk-apps/manufacturing.svg"),
	"Projects": module_icon("desk-apps/projects.svg"),
	"Quality": module_icon("desk-apps/quality.svg"),
	"Selling": module_icon("desk-apps/selling.svg"),
	"Stock": module_icon("desk-apps/stock.svg"),
	"Support": module_icon("desk-apps/support.svg"),
	"Subcontracting": module_icon("desk-apps/subcontracting.svg"),
	"ERPNext Settings": module_icon("desk-apps/reybill-settings.svg"),
	"E-Invoicing": module_icon("desk-apps/reybill-e-invoicing.svg"),
	# Hidden legacy ReyBill launcher: not part of the 2026 set, keeps its approved PNG.
	"ERPNext": module_icon("reybill-icon-reybill.png"),
	# Accounting workspace
	"Invoicing": module_icon("accounting-workspace/invoicing.svg"),
	"Payments": module_icon("accounting-workspace/payments.svg"),
	"Financial Reports": module_icon("accounting-workspace/financial-reports.svg"),
	"Accounts Setup": module_icon("accounting-workspace/accounts-setup.svg"),
	"Taxes": module_icon("accounting-workspace/taxes.svg"),
	"Banking": module_icon("accounting-workspace/banking.svg"),
	"Budget": module_icon("accounting-workspace/budget.svg"),
	"Share Management": module_icon("accounting-workspace/share-management.svg"),
	"Subscription": module_icon("accounting-workspace/subscription.svg"),
	# ReyBill Work workspace
	"Automation": module_icon("reybill-work-workspace/automation.svg"),
	"Build": module_icon("reybill-work-workspace/build.svg"),
	"Data": module_icon("reybill-work-workspace/data.svg"),
	"Email": module_icon("reybill-work-workspace/email.svg"),
	"Integrations": module_icon("reybill-work-workspace/integrations.svg"),
	"Printing": module_icon("reybill-work-workspace/printing.svg"),
	"System": module_icon("reybill-work-workspace/system.svg"),
	"Users": module_icon("reybill-work-workspace/users.svg"),
	"Website": module_icon("reybill-work-workspace/website.svg"),
}

SIDEBAR_LABELS = {
	"ERPNext": "ReyBill",
	"Frappe Framework": "ReyBill Framework",
	"Frappe": "ReyBill",
}

DESKTOP_LABELS = {
	"Framework": "ReyBill Work",
	"ERPNext Settings": "ReyBill Settings",
	"ERPNext": "ReyBill",
	"Frappe Framework": "ReyBill Framework",
}

MENU_LABELS = {
	"About": "About ReyBill",
	"Frappe Support": "ReyBill Support",
}
