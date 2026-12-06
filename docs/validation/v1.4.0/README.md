# Validation: ReyBill Core v1.4.0 (icon system 2026)

**Date:** 2026-12-06
**Environment:** ReyBill staging (`reybill-Testing`), sites `reybill.localhost` and `rental-test.localhost`. Frappe 16.36.1, ERPNext 16.37.0.

## Asset import

- **Source:** `reybill-icons-2026.zip`. Its `svg/` and `sprite/` folders were copied into `reybill_core/public/images/branding/module-icons/`.
- **Count:** 34 SVGs, in three groups (desk-apps 16, accounting-workspace 9, reybill-work-workspace 9).
- **Integrity:** every copy matches the source SHA-256. The hashes are recorded in `manifest.json`.
- **Sprite:** 34 `<symbol>` elements (`icon-reybill-<slug>`), sprite SHA-256 starts with `1b25b45d65a2`.
- **Not imported:** the 2 alternative E-Invoicing directions and the PNG renditions.

## Automated tests

| Suite | Result |
|---|---|
| `tests/test_module_icon_set.py` (new) | 7/7 pass |
| `node --test tests/*.test.cjs` | 28/28 pass |
| `python -m unittest discover -p "test_*.py"` (tests/) | 51/54 pass. The 3 errors are in `test_crm_registration`: they parse a locally branded `crm/hooks.py` on the staging bench (`BRANDING['appName']`). They existed before this release and are unrelated to it. |

## Server checks (after `bench build --app reybill_core`, clear-cache and a restart)

- All **36** `MODULE_ICONS` entries return. They point to 34 distinct SVG files (`reybill-crm.svg` is used by both `Frappe CRM` and `CRM`) and 1 legacy PNG. Each returns **HTTP 200** with an `image/*` content type through the staging web server.
- Over HTTPS, `https://staging.reybill.com/assets/reybill_core/images/branding/module-icons/desk-apps/reybill-e-invoicing.svg` returns 200 `image/svg+xml`.
- On both sites, `/api/method/ping` and `/login` return 200.
- No database records were changed (no migration). Desktop Icon records, routes and saved layouts are untouched.

## Visual check

The authenticated Desk check is done by the owner on `https://staging.reybill.com/app`:
- Desktop tiles, the Accounting and ReyBill Work folders, sidebar headers and workspace headers show the 2026 icons.
- ReyBill AI, Equipment Tracker (Rental) and My Workspaces keep their own icons.
- No broken image appears.

The Playwright validators (`tests/validate_module_icons.py`, `tests/validate_home_accounting.py`) were updated to the new folder layout. They need Playwright, which isn't installed on the staging bench.
