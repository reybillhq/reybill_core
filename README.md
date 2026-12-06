# ReyBill Core

[![Release](https://img.shields.io/github/v/release/reybillhq/reybill_core?label=release&color=9A1D5A)](https://github.com/reybillhq/reybill_core/releases/latest)
[![Frappe](https://img.shields.io/badge/Frappe-v16-0089ff)](https://frappe.io/framework)
[![ERPNext](https://img.shields.io/badge/ERPNext-v16-0089ff)](https://erpnext.com)
[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a)](license.txt)

ReyBill Core brands and integrates the ReyBill platform on **Frappe Framework v16** and **ERPNext v16**. It changes what users see: names, logos, icons, theme, About and Help. It does **not** change Frappe or ERPNext source, technical identities, routes or business behavior.

## Features

- **Icon system 2026** (new in v1.4.0): 34 ReyBill icons for Desk apps, the Accounting workspace and the ReyBill Work workspace, including E-Invoicing and ReyBill CRM. See [Module icons](docs/REYBILL_MODULE_ICONS.md).
- **Desktop naming and order:** ReyBill Work, ReyBill Settings, ReyBill CRM. Labels are presentation only; internal names stay native.
- **Branding:** Desk navbar logo (theme-aware), favicon, login, forgot and reset pages, SVG splash, theme, Setup Wizard.
- **About, Help and Support:** ReyBill About dialog and Support link.
- **Platform hygiene:** upstream update notices suppressed; the legacy ERPNext CRM workspace hidden; saved Desktop layouts preserved across migrations.
- **Versioned assets:** every brand asset URL carries the app version and a content hash, so browsers never show stale artwork.

## Requirements

| Component | Version |
|---|---|
| Frappe Framework | v16 (`>=16.0.0-dev,<17.0.0`) |
| ERPNext | v16 |
| Python | 3.14 |

## Installation

```bash
cd ~/frappe-bench
bench get-app https://github.com/reybillhq/reybill_core.git --branch version-16
bench --site <site> install-app reybill_core
bench build --app reybill_core
bench restart
```

## Updating

```bash
cd ~/frappe-bench/apps/reybill_core
git fetch --tags && git checkout v1.4.0     # or: git pull (to follow version-16)
cd ~/frappe-bench
bench --site <site> migrate                 # only if the changelog asks for it
bench build --app reybill_core
bench --site <site> clear-cache
bench restart
```

`bench build` matters after every update: brand assets and scripts are cached by the browser until the build changes. Upgrade steps for each version are in the [changelog](CHANGELOG.md).

## Project layout

| Path | Purpose |
|---|---|
| `reybill_core/branding.py` | Single source of truth: names, labels, logos and `MODULE_ICONS` |
| `reybill_core/boot.py` | Puts the branding data into the Desk boot without touching cached source data |
| `reybill_core/public/js/` | Desk adapters: module icons, navigation, About, logos, Setup Wizard |
| `reybill_core/public/css/` | Navbar logo, module icons, theme, login |
| `reybill_core/public/images/branding/` | Logos, favicon, splash, `module-icons/` (2026 set) |
| `reybill_core/setup.py` | Idempotent branding setup after install and migrate |
| `tests/` | Unit and contract tests (Python and Node), plus Playwright browser validators |
| `docs/` | Branding asset reference, module icons, audits and validation records |

## Testing

```bash
# Python contract and unit tests (no bench needed)
cd tests && python -m unittest discover -p "test_*.py"

# JavaScript adapter tests
node --test tests/*.test.cjs
```

The Playwright validators in `tests/validate_*.py` run against a test site, with a protected temporary session. Never run them against a real user's saved layout.

## Documentation

| Document | Contents |
|---|---|
| [CHANGELOG.md](CHANGELOG.md) | Release history and upgrade steps |
| [docs/REYBILL_MODULE_ICONS.md](docs/REYBILL_MODULE_ICONS.md) | Icon system 2026: layout, mapping, adding icons, verification |
| [docs/BRANDING_ASSETS.md](docs/BRANDING_ASSETS.md) | Logos, favicon, splash and their rules |
| [docs/WHITE_LABEL_AUDIT.md](docs/WHITE_LABEL_AUDIT.md) | White-label audit of the platform |
| [docs/CRM_INTEGRATION_AUDIT.md](docs/CRM_INTEGRATION_AUDIT.md) | CRM integration audit |
| [docs/validation/](docs/validation/) | Validation records per release |

## Contributing

- Work on `develop`; releases are tagged on `version-16`.
- Never modify Frappe or ERPNext core. Use hooks, boot data, CSS and the existing adapters.
- Branding changes only touch branding: labels, logos, icons, colors and styling.
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/).
- Run the tests above, and update the changelog and documentation with every change.

This app uses `pre-commit` (ruff, eslint, prettier, pyupgrade):

```bash
cd apps/reybill_core
pre-commit install
```

## License

MIT
