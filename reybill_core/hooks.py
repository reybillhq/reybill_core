from reybill_core.branding import branding_asset_url

app_name = "reybill_core"
app_title = "Reybill Core"
app_publisher = "Reybill"
app_description = "Core branding and platform integration for Reybill"
app_email = "info@reybill.com"
app_license = "mit"

# Presentation only: keep standard records and navigation identifiers unchanged.
extend_bootinfo = "reybill_core.boot.extend_bootinfo"
page_js = {"desktop": "public/js/desktop_naming.js"}
# Native wizard awaits these assets before language/user loading and construction.
setup_wizard_requires = "/assets/reybill_core/js/setup_wizard_branding.js"
# v16 refreshes Navbar Settings after extend_bootinfo; adapt the final Desk context.
update_website_context = "reybill_core.website.update_website_context"
after_install = ["reybill_core.setup.apply_branding", "reybill_core.print_formats.install"]
after_migrate = ["reybill_core.setup.apply_branding", "reybill_core.print_formats.install"]
# Official request-dispatch hooks: no setting writes or background-check changes.
override_whitelisted_methods = {
	"frappe.utils.change_log.show_update_popup": "reybill_core.update_policy.show_update_popup",
	"frappe.desk.desktop.get_workspaces": "reybill_core.navigation.get_workspaces",
}
web_include_css = ["/assets/reybill_core/css/login_branding.css"]
app_include_css = [
	branding_asset_url("css/desk_navbar_logo.css"),
	branding_asset_url("css/module_icons.css"),
	branding_asset_url("css/reybill_theme.css"),
]
jinja = {"methods": ["reybill_core.website.get_splash_config"]}
app_include_js = [
	branding_asset_url("js/about.js"),
	branding_asset_url("js/navigation.js"),
	"/assets/reybill_core/js/desk_branding.js",
	"/assets/reybill_core/js/desktop_logo.js",
	branding_asset_url("js/module_icons.js"),
]

# Apps
# ------------------

required_apps = ["erpnext"]

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "reybill_core",
# 		"logo": "/assets/reybill_core/logo.png",
# 		"title": "Reybill Core",
# 		"route": "/reybill_core",
# 		"has_permission": "reybill_core.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/reybill_core/css/reybill_core.css"
# app_include_js = "/assets/reybill_core/js/reybill_core.js"

# include js, css files in header of web template
# web_include_css = "/assets/reybill_core/css/reybill_core.css"
# web_include_js = "/assets/reybill_core/js/reybill_core.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "reybill_core/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "reybill_core/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "reybill_core.utils.jinja_methods",
# 	"filters": "reybill_core.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "reybill_core.install.before_install"
# after_install = "reybill_core.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "reybill_core.uninstall.before_uninstall"
# after_uninstall = "reybill_core.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "reybill_core.utils.before_app_install"
# after_app_install = "reybill_core.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "reybill_core.utils.before_app_uninstall"
# after_app_uninstall = "reybill_core.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "reybill_core.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "reybill_core.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["reybill_core.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"reybill_core.tasks.all"
# 	],
# 	"daily": [
# 		"reybill_core.tasks.daily"
# 	],
# 	"hourly": [
# 		"reybill_core.tasks.hourly"
# 	],
# 	"weekly": [
# 		"reybill_core.tasks.weekly"
# 	],
# 	"monthly": [
# 		"reybill_core.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "reybill_core.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "reybill_core.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "reybill_core.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "reybill_core.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["reybill_core.utils.before_request"]
# after_request = ["reybill_core.utils.after_request"]

# Job Events
# ----------
# before_job = ["reybill_core.utils.before_job"]
# after_job = ["reybill_core.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"reybill_core.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

# Native print extensions; retain existing branding and platform behavior.
doctype_js = {
	doctype: "public/js/print_bank_account.js" for doctype in ("Sales Invoice", "Sales Order", "Dunning")
}
doc_events = {
	doctype: {
		"validate": "reybill_core.print_formats.banking.validate_bank_account",
		"before_submit": "reybill_core.print_formats.banking.freeze_bank_details",
		"before_update_after_submit": "reybill_core.print_formats.banking.protect_bank_snapshot",
		"before_cancel": "reybill_core.print_formats.banking.protect_bank_snapshot",
	}
	for doctype in ("Sales Invoice", "Dunning")
}
