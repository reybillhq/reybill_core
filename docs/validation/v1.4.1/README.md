# Validation: ReyBill Core v1.4.1 (Accounting icon revision)

**Date:** 2026-12-06. **Environment:** ReyBill staging, sites `reybill.localhost` and `rental-test.localhost`.

- **Icon file:** `desk-apps/accounting.svg` was replaced byte-for-byte from `reybill-icons-3-new.zip`. Its SHA-256 changed from `1e2a9d32ea2c…` to `cca84121e02c…`, and the new value is recorded in `manifest.json`.
- **Sprite:** the Accounting `<symbol>` was replaced. The sprite still contains all 34 symbols, and the test confirms it.
- **Tests:** `test_module_icon_set` (7/7), `test_branding_assets`, `test_desktop_launchers` and `test_about` all pass. `node --test tests/*.test.cjs` passes 28/28.
- **Server:** after the build, clear-cache and restart, every `MODULE_ICONS` URL returns HTTP 200 as an image, and the Accounting URL carries the new `h=` hash.
- **Scope:** no database or Desktop Icon record changes, and no other icon changed.
