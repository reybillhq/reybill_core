# Print integration

The six templates live in `reybill_core/templates/print/formats/` and import
`rb_common.html` **with context**, preserving `doc`, language and the safe native
Jinja globals. No production Python rendering helper is needed. The library
exports `t`, `lang`, `company`, address/party/bank data, VAT breakdown and service
period variables; macros include `num`, `money`, `qty`, `pct`, `dt`, `address`,
`head`, `letter`, `greeting`, `checks`, `pay_box`, `closing`, `footer`,
`footer_internal`, `qr_svg`, `uom_cell` and `item_meta` (consult the source for
arguments). Add a language by copying the `en` block of `T`; unknown languages
use English. Add a format to the single `FORMATS` manifest and supply its template,
tests and user documentation.

## Installed v16 contracts

The local source exposes Google Font as `Print Format.font`, not `google_font`.
Standard-format writes are accepted under `frappe.flags.in_install`,
`frappe.flags.in_migrate` or the test runner. The installer scopes `in_install`
and `in_import`, restoring their old values even on error. The latter prevents
standard JSON exports in developer mode. It never enables developer mode or
bypasses validation. The existing module's technical name is resolved from its
`app_name`; it is not renamed for branding.

The native Jinja loader uses a PrefixLoader for app-package paths. Its safe
render context provides `json.loads`, `_`, `frappe.lang`, `frappe.get_doc`,
`frappe.get_all`, database reads, `formatdate`, `getdate` and `add_days`.

## Installation and defaults

`after_install` and `after_migrate` retain the branding callback, then call
`print_formats.install`: sync managed formats, create/update custom fields, set
eligible defaults. A managed record is saved only when its content or managed
metadata differs; a no-op run preserves timestamps. The HTML field includes one
app template and CSS is the entire shared stylesheet. This avoids duplicate HTML
sources and stale serialized CSS in standard JSON. Managed font/disabled/module
metadata are reconciled as well as HTML/CSS. Another custom default is preserved.
Property setters use the native API and are only written when the effective
choice changes. Custom fields use the native idempotent API with validation.

The **first stylesheet rule must remain exactly the supplied `.print-format`
page-margin rule**. The PDF engine extracts its 12/45/25/20 mm values. The following
`html body .print-format` rule resets element margins without becoming a PDF
option. Do not put a higher-level `.print-format` margin rule later in the file.
Native page numbers are hidden; the footer fills its own page/topage spans.

## Banking lifecycle

The optional company-bound Link field selects a bank on Sales Invoice, Sales Order
and Dunning. Native validate hooks on invoices/dunnings repair an invalid selection
using default/oldest-IBAN precedence. `before_submit` derives a hidden JSON snapshot
from server-owned Company, Bank and Bank Account records; client snapshots are
cleared on draft saves. `before_update_after_submit` rejects edits to the selected
account/snapshot. Snapshots include an explicit no-account state. Submitted prints
use these snapshots, including when a master is later disabled or edited. Older
submitted documents without snapshots retain the supplied live fallback; installation
never rewrites historical documents. A Link alone would not freeze IBAN/BIC.

The library change for snapshots is limited to bank selection and holder/QR values;
layout and tax calculations remain supplied. Cancellation also verifies the persisted company/bank fields before native cancellation.
Native permissions and accounting
validation still govern document writes. Payment balances intentionally remain live.

## Tests and CI

Run the two supplied offline commands from the repository root:

```sh
python reybill_core/tests/print_offline/test_phase1.py
python reybill_core/tests/print_offline/suite_invoice.py reybill_core/templates/print/formats/reybill_invoice.html reybill_core/templates/print/rb_print.css
```

Dependencies: `jinja2 cairosvg opencv-python-headless numpy`. These supplied dynamic
fixture scripts execute a shared stub prelude; they are excluded from Ruff rather
than restructured. Their output directory is ignored. Both run in CI.

Run native tests only on an isolated test site with business modules installed:

```sh
bench --site <test-site> migrate
bench --site <test-site> run-tests --module reybill_core.tests.test_print_formats
```

Native PDF QR checks additionally need Ghostscript and `opencv-python-headless numpy zxing-cpp`
in the test environment. They rasterize the actual PDFs and decode the payment codes,
including after a native payment settles the invoice.

Native tests create validated synthetic company/party/item/bank/transaction records
and roll them back. They cover default preservation and timestamp idempotence,
DE/EN native rendering for all six formats, fallback language, 45-line invoice
footers, paid-code visibility and bank snapshot integrity. Existing Python/Node
contract suites remain required on the supported runtime/business pair
(16.36.1 / 16.37.0). CI also runs the native print suite on current v16 branches.
Existing Core desktop adapters are not certified against all current v16 UI API
changes; that broader compatibility work is outside the print integration.
See the workflow for CI services, pinned tags and commands.
Do not commit generated PDFs, sessions, site configuration or test credentials.

## Deployment and release

Back up staging before migration. Use the host's established service manager;
never launch a development server in place of it. Migrate, build app assets after
checking available RAM plus free swap exceeds 1.5 GB, restart web/workers and clear
cache. Run heavy commands sequentially. Review the user-guide smoke checks.

Work is on `feature/print-formats-phase1`, with a minor version bump and changelog.
Push that branch and open a PR into the development branch. After approval and
merge, create the annotated version tag and GitHub release. Do not tag or publish
a release before approval and merge.

## Typography compatibility

The installed legacy print view selects a Google Font name without loading its
font files. The unmodified handoff therefore rendered with a substitute font and
changed `Nr.` into `№`. Local Inter WOFF faces (400/500/600/700) are bundled under
`public/fonts/inter` and referenced by appended font-face rules. The first margin
rule and supplied layout rules are unchanged. Faces come from the installed
Inter assets, converted from WOFF2 to the legacy renderer's WOFF container with
FontTools; font outlines and names are unchanged. The original Inter copyright
and SIL Open Font License are retained in `public/fonts/inter/OFL.txt`.
The optional `format("woff")` hint is omitted: the installed PDF URL expander
inserts `!important` after a relative CSS URL and corrupts a following format hint.
Project source: https://github.com/rsms/inter. Native PDF regressions check the
literal number labels and embedded Inter font to prevent a fallback regression.

## Native footer compatibility

The installed PDF footer wrapper adds 15 mm top padding, which pushed the supplied
footer below the physical page with the required 45 mm bottom margin. App CSS now
sets print-only body top padding to zero (the main body already has zero padding)
and gives the legal-details column 33% width for long registration text. No page
margin or document layout rule was replaced. A native multi-page regression checks
page-number coordinates stay at least 10 PDF points above the bottom edge, as well
as repeated company/tax content. These changes were driven by real native renders;
offline footer simulations alone could not detect the wrapper mismatch.
