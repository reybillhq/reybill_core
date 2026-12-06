# ReyBill module icons: icon system 2026

ReyBill Core replaces the Frappe v16 Desk module icons with ReyBill artwork. It does this **without changing Frappe or ERPNext source, database records, routes, app identities or saved layouts**. This page describes the icon set shipped since **v1.4.0**.

## At a glance

| | |
|---|---|
| Artwork | ReyBill icon system 2026: 34 production icons, SVG master files (512 × 512 viewBox) |
| Location | `reybill_core/public/images/branding/module-icons/` |
| Single source of truth | `MODULE_ICONS` in `reybill_core/branding.py` |
| Delivery | `frappe.boot.reybill_branding.module_icons`, applied by `public/js/module_icons.js` |
| Cache busting | Every URL carries `?v=<app version>&h=<12-char SHA-256 of the file>` |
| Migration needed | No. Updating the code, then `bench build --app reybill_core`, then a restart is enough. |
| Contract test | `tests/test_module_icon_set.py` |

## Folder layout

```text
module-icons/
├── desk-apps/                 16 Desk app tiles (incl. ReyBill E-Invoicing)
├── accounting-workspace/       9 Accounting folder entries
├── reybill-work-workspace/     9 ReyBill Work (Framework) folder entries
├── sprite/reybill-icons.svg   all 34 icons as <symbol id="icon-reybill-<slug>">
├── manifest.json              label, slug, group, path and SHA-256 of every shipped icon
└── reybill-icon-reybill.png   legacy artwork of the hidden ReyBill launcher (not in the 2026 set)
```

- The SVGs are copied **byte-for-byte** from the approved pack (`reybill-icons-2026.zip`). `manifest.json` stores each file's SHA-256, and the contract test fails if a file differs.
- Every SVG is self-contained: no scripts and no external references. Gradient and filter IDs are unique per icon (`rb-<slug>-…`), so several icons can sit inline on one page.
- **Not shipped:** the pack's PNG renditions (16–1024 px), because no Desk surface needs a raster image, and the two *alternative* E-Invoicing directions, which are marked "do not ship".
- **Do not recolor the SVGs.** The burgundy tile (#9A1D5A → #74003A → #52002A) is part of the brand.

## Mapping

`MODULE_ICONS` is keyed by the original **Desktop Icon document name**. That name never changes with translation or relabeling. "ReyBill Work" and "ReyBill Settings" are only display labels for `Framework` and `ERPNext Settings`.

### Desk apps

| Desktop Icon name | Label shown | Icon |
|---|---|---|
| `Framework` | ReyBill Work | `desk-apps/reybill-work.svg` |
| `Frappe CRM` | ReyBill CRM | `desk-apps/reybill-crm.svg` |
| `CRM` | CRM (ERPNext CRM workspace) | `desk-apps/reybill-crm.svg` |
| `Home` | Home | `desk-apps/home.svg` |
| `Organization` | Organization | `desk-apps/organization.svg` |
| `Accounting` | Accounting (folder) | `desk-apps/accounting.svg` (T-account, since v1.4.1) |
| `Assets` | Assets | `desk-apps/assets.svg` |
| `Buying` | Buying | `desk-apps/buying.svg` |
| `Manufacturing` | Manufacturing | `desk-apps/manufacturing.svg` |
| `Projects` | Projects | `desk-apps/projects.svg` |
| `Quality` | Quality | `desk-apps/quality.svg` |
| `Selling` | Selling | `desk-apps/selling.svg` |
| `Stock` | Stock | `desk-apps/stock.svg` |
| `Support` | Support | `desk-apps/support.svg` |
| `Subcontracting` | Subcontracting | `desk-apps/subcontracting.svg` |
| `ERPNext Settings` | ReyBill Settings | `desk-apps/reybill-settings.svg` |
| `E-Invoicing` | E-Invoicing (eu_einvoice) | `desk-apps/reybill-e-invoicing.svg` |
| `ERPNext` | hidden ReyBill launcher | `reybill-icon-reybill.png` (legacy, unchanged) |

### Accounting workspace

| Desktop Icon name | Icon |
|---|---|
| `Invoicing` | `accounting-workspace/invoicing.svg` |
| `Payments` | `accounting-workspace/payments.svg` |
| `Financial Reports` | `accounting-workspace/financial-reports.svg` |
| `Accounts Setup` | `accounting-workspace/accounts-setup.svg` |
| `Taxes` | `accounting-workspace/taxes.svg` |
| `Banking` | `accounting-workspace/banking.svg` |
| `Budget` | `accounting-workspace/budget.svg` |
| `Share Management` | `accounting-workspace/share-management.svg` |
| `Subscription` | `accounting-workspace/subscription.svg` |

### ReyBill Work workspace

| Desktop Icon name | Icon |
|---|---|
| `Automation` | `reybill-work-workspace/automation.svg` |
| `Build` | `reybill-work-workspace/build.svg` |
| `Data` | `reybill-work-workspace/data.svg` |
| `Email` | `reybill-work-workspace/email.svg` |
| `Integrations` | `reybill-work-workspace/integrations.svg` |
| `Printing` | `reybill-work-workspace/printing.svg` |
| `System` | `reybill-work-workspace/system.svg` |
| `Users` | `reybill-work-workspace/users.svg` |
| `Website` | `reybill-work-workspace/website.svg` |

### Intentionally not mapped

These launchers keep the icon their own app ships:

- **ReyBill AI** (`reybill_ai`)
- **Reybill Equipment Tracker**, the "Rental" icon. The 2026 brief says Rental keeps its current icon.
- **My Workspaces** (Frappe)

## How the icons reach the screen

1. `branding.py` builds each URL with `branding_asset_url()`. A new release or changed file bytes produce a new URL, so browsers never keep stale artwork.
2. `boot.py` copies the map into `frappe.boot.reybill_branding.module_icons`.
3. `module_icons.js` wraps three native functions, and only for names in the map:
   - `frappe.utils.get_desktop_icon()`: sidebar headers and the Workspaces menu
   - a guarded wrapper on `DesktopIcon.render_folder_thumbnail()`: Desktop tiles, including folder tiles and the add/edit modal
   - `Workspace.show_page()`: the workspace header icon, when that workspace is in the map

   Unmapped names stay native. Nothing is observed, polled or replaced globally.
4. `module_icons.css` makes the tile container transparent and fits the artwork with `object-fit: contain`. It applies to light and dark themes and never adds filters. Sidebar rules match any image under `/module-icons/`, subfolders included.

**Accounting change:** since v1.4.0, the Accounting folder tile uses the Accounting icon from the 2026 set. The earlier 512 px composite of four child icons (`reybill-icon-accounting.png`, `scripts/build_accounting_icon.py`) was removed with the other v1.3 PNGs.

### Icon revisions

| Version | Icon | Change | Source |
|---|---|---|---|
| 1.4.1 | Accounting | Coin replaced by the T-account (debit/credit cross) | `reybill-icons-3-new.zip` |

To replace an icon in place: copy the new file over the old one, then update its `sha256` in `manifest.json` and its `<symbol>` in the sprite. The `?h=` hash in the URL changes automatically, so browsers fetch the new artwork.

## Adding or replacing an icon

1. Get the approved SVG from design. Don't redraw, crop, recolor or optimize it.
2. Copy it into the right group folder, and add or update its entry in `manifest.json` (label, slug, group, path, SHA-256). If it should also be in the sprite, update `sprite/reybill-icons.svg`.
3. Find the **Desktop Icon document name**: Desk → Desktop Icon list, or `frappe.get_all("Desktop Icon", fields=["name", "label"])`. Never use a translated label.
4. Add one line to `MODULE_ICONS`, and the same pair to `EXPECTED` in `tests/test_module_icon_set.py`.
5. Run the tests, then `bench build --app reybill_core`, clear the cache and restart. No migration is needed.

## Verification

- **Fast (no bench):**
  ```bash
  cd tests && python -m unittest test_module_icon_set
  ```
  This checks the map against the agreed rollout, that every file exists and every URL is versioned, the manifest hashes, that no alternatives are shipped, that unmapped launchers stay unmapped, that the SVGs are self-contained with unique IDs, and that the sprite is complete.
- **Server:** every `MODULE_ICONS` URL must return HTTP 200 with an `image/*` content type (see [validation/v1.4.0](validation/v1.4.0/README.md)).
- **Browser:** `tests/validate_module_icons.py` and `tests/validate_home_accounting.py` (Playwright, run with a protected temporary session, never Reset on a real user's layout). They compare the served bytes with the shipped files.

## Rollback

Reinstall the previous release (`git checkout v1.3.2`), then `bench build --app reybill_core`, clear the cache and restart. No database record was changed, so nothing needs to be restored.
