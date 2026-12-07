# Changelog

All notable changes to Reybill Core are recorded here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [1.5.0] - 2026-12-07

### Added
- Print formats Phase 1: six German/English document formats with shared templates,
  native installation, preserved custom defaults and company-bound bank selection.
- Submitted invoice/dunning bank snapshots preserve holder, bank name, IBAN and BIC.
- Offline and native integration regressions, CI and printing/user documentation.

### Upgrade
- Back up, migrate, build app assets, restart the established web/worker services
  and clear caches. Existing submitted documents are not backfilled. Custom print
  defaults are preserved; select a Reybill format explicitly where desired.
- Complete the documented visual and banking-app smoke checks before production use.

## [1.4.1] - 2026-12-06

### Changed
- The **Accounting** Desk icon now shows a T-account (the debit/credit cross) instead of the coin.
  - Source: `reybill-icons-3-new.zip`.
  - The file is replaced in place (`module-icons/desk-apps/accounting.svg`), so the mapping, URL path and Desktop Icon records are unchanged. The `?h=` content hash in the URL changes, so browsers load the new artwork.
  - The Accounting `<symbol>` in `sprite/reybill-icons.svg` and the SHA-256 values in `manifest.json` are updated.
- The Reybill AI and Heavy Equipment icons in the same pack belong to their own apps (`reybill_ai`, `reybill_equipment_tracker`) and are not shipped in Reybill Core.

### Upgrade
```bash
cd apps/reybill_core && git fetch --tags && git checkout v1.4.1 && cd ../..
bench build --app reybill_core
bench --site <site> clear-cache
bench restart
```

## [1.4.0] - 2026-12-06

### Added
- **Reybill icon system 2026.** 34 production icons replace the Desk module artwork: 16 Desk apps, 9 Accounting workspace entries and 9 Reybill Work workspace entries.
  - **Format and location:** self-contained SVG master files (512 × 512) in `public/images/branding/module-icons/<group>/`.
  - **Extras:** a sprite (`sprite/reybill-icons.svg`) and a `manifest.json` with the SHA-256 of every file.
- New icons for launchers that showed the native icon until now:
  - the **Reybill Work** workspace entries: Automation, Build, Data, Email, Integrations, Printing, System, Users, Website
  - **E-Invoicing** (`eu_einvoice`)
  - the **Reybill CRM** app launcher (`Frappe CRM`)
- Contract test `tests/test_module_icon_set.py` (7 tests). It checks:
  - that the map matches the agreed rollout
  - that every file exists and every URL is versioned
  - the manifest hashes
  - that no alternative designs are shipped
  - that unmapped launchers stay unmapped
  - that the SVGs are self-contained, with no scripts, no external references and unique IDs
  - that the sprite is complete
- `docs/REYBILL_MODULE_ICONS.md` rewritten for the 2026 set; validation record in `docs/validation/v1.4.0/`.

### Changed
- `MODULE_ICONS` (`branding.py`) now points at the 2026 SVGs, through a small `module_icon()` helper. Lookups still use the stable Desktop Icon document names, and URLs keep the `?v=&h=` cache busting.
- The **Accounting** folder tile uses the 2026 Accounting icon instead of the composite of four child icons.
- The browser validators (`tests/validate_module_icons.py`, `tests/validate_home_accounting.py`) now read the new folder layout.

### Removed
- The 24 module PNGs of the v1.3 set (`module-icons/reybill-icon-*.png`), except `reybill-icon-reybill.png`. The hidden legacy Reybill launcher still uses it.
- `scripts/build_accounting_icon.py` and `tests/test_accounting_composite.py`, which belonged to the removed Accounting composite.

### Unchanged on purpose
- The icons of **Reybill AI**, **Reybill Equipment Tracker** (Rental) and **My Workspaces**.
- The favicon, logos, splash, `Reybill_desk_icon.png`, and all routes, app identities, Desktop Icon records and saved layouts.
- No database migration, no change to Frappe, ERPNext or other apps.

### Upgrade
```bash
cd apps/reybill_core && git fetch --tags && git checkout v1.4.0 && cd ../..
bench build --app reybill_core
bench --site <site> clear-cache
bench restart
```

## [1.3.2] - 2026-11-04
### Changed
- Upstream Frappe, ERPNext and Frappe CRM update-availability popups are suppressed. Background update checking still runs.
- ERPNext's legacy CRM is hidden from customer-facing navigation. Its DocTypes, data and APIs stay as they are, and so do the standalone Frappe CRM app and its `/crm` route.
- Added CRM identity and integration regression coverage.

## [1.3.1] - 2026-10-16
### Changed
- Added Frappe Cloud v16 compatibility metadata.
- Removed the redundant Reybill Core Desktop launcher.
- White-labelled the initial Setup Wizard branding, in English and German.
- Existing customized Desktop layouts are preserved during migration.

## [1.3.0] - 2026-10-08
### Added
- Dynamic About metadata, which reports the installed apps.

## [1.1.0] - 2026-10-04
### Added
- The first Reybill module icon system (PNG), mapped through `MODULE_ICONS`.

## [1.0.0] - 2026-10-04
### Added
- First stable base for Frappe v16 and ERPNext v16:
  - Desktop naming and order
  - CRM and Help branding
  - Reybill About and Support
  - Login, Forgot and Reset branding
  - favicon and app identity
  - versioned official assets
  - SVG splash with fallback
  - a theme-aware Desk logo

[1.4.1]: https://github.com/reybillhq/reybill_core/compare/v1.4.0...v1.4.1
[1.4.0]: https://github.com/reybillhq/reybill_core/compare/v1.3.2...v1.4.0
[1.3.2]: https://github.com/reybillhq/reybill_core/compare/v1.3.1...v1.3.2
[1.3.1]: https://github.com/reybillhq/reybill_core/compare/v1.3.0...v1.3.1
[1.3.0]: https://github.com/reybillhq/reybill_core/compare/v1.1.0...v1.3.0
[1.1.0]: https://github.com/reybillhq/reybill_core/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/reybillhq/reybill_core/releases/tag/v1.0.0
