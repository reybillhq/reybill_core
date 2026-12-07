# Reybill Core

[![Release](https://img.shields.io/github/v/release/reybillhq/reybill_core?label=release&color=9A1D5A)](https://github.com/reybillhq/reybill_core/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a)](license.txt)

Reybill Core provides branding, navigation and business document printing for the **Reybill platform v16**. It provides names, logos, icons, themes, About/Help and shared print formats. It does **not** change upstream platform source, technical identities or routes.

## Features

- **Icon system 2026** (new in v1.4.0): 34 Reybill icons for Desk apps, the Accounting workspace and the Reybill Work workspace, including E-Invoicing and Reybill CRM. See [Module icons](docs/REYBILL_MODULE_ICONS.md).
- **Desktop naming and order:** Reybill Work, Reybill Settings, Reybill CRM. Labels are presentation only; internal names stay native.
- **Branding:** Desk navbar logo (theme-aware), favicon, login, forgot and reset pages, SVG splash, theme, Setup Wizard.
- **About, Help and Support:** Reybill About dialog and Support link.
- **Platform hygiene:** upstream update notices suppressed; the legacy CRM workspace hidden; saved Desktop layouts preserved across migrations.
- **Versioned assets:** every brand asset URL carries the app version and a content hash, so browsers never show stale artwork.

## Requirements

| Component | Version |
|---|---|
| Platform runtime | v16 (`>=16.0.0-dev,<17.0.0`) |
| Business modules | v16 |
| Python | 3.14 |

## Installation

```bash
cd ~/frappe-bench
bench get-app https://github.com/reybillhq/reybill_core.git --branch version-16
bench --site <site> install-app reybill_core
bench build --app reybill_core
# Restart your configured web and worker services
```

## Updating

```bash
cd ~/frappe-bench/apps/reybill_core
git fetch --tags && git checkout <approved-tag>  # or follow version-16
cd ~/frappe-bench
bench --site <site> migrate                 # only if the changelog asks for it
bench build --app reybill_core
bench --site <site> clear-cache
# Restart your configured web and worker services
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
- Never modify upstream platform source. Use hooks, boot data, CSS and the existing adapters.
- Preserve native permissions, stock and accounting behavior.
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/).
- Run the tests above, and update the changelog and documentation with every change.

This app uses `pre-commit` (ruff, eslint, prettier, pyupgrade):

```bash
cd apps/reybill_core
pre-commit install
```

## License

MIT

## Print formats

Phase 1 provides invoices/credit notes, order confirmations, delivery notes,
dunnings, purchase orders and internal pick lists in German and English.
Install/migrate synchronizes the six Reybill formats and sets eligible defaults,
while preserving another custom default. Submitted invoices/dunnings freeze their
printed bank details. See [Print formats](docs/print-formats/README.md) and the
[user guide](docs/print-formats/user-guide.md).
