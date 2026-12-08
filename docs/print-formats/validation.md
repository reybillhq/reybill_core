# Phase 1 validation

Validated on 7 December 2026 against the installed v16 runtime 16.36.1 and business
modules 16.37.0. No upstream source was changed. The development branch is the PR
base; the protected release branch was not pushed or tagged.

## Automated checks

- Both supplied offline commands pass, including original compliance/QR scenarios
  and an added frozen-bank regression with disabled/edited masters.
- Native module suite: **8 tests, OK**. All six formats render
  in German/English as native PDFs with Inter embedded; number labels stay literal.
  Cases cover idempotent install timestamps, custom default preservation, validated
  item/batch/expiry/tax fixtures, dunning submission, foreign-company fallback,
  immutable submitted bank details, forged native/direct cancellation, no-bank snapshots,
  a 45-line invoice with repeated footer content and visible page-number coordinates,
  unknown-language fallback and paid GiroCode suppression. Actual PDF pages are
  rasterized and scanned with ZXing; a native posted payment settles the test
  invoice before the paid PDF is checked. No print-only balance mutation is used.
- Existing Python contracts: **54 tests, OK**. One stale CRM test helper now reads
  the actually installed app's static branding metadata rather than assuming every
  assignment is a literal. Route, asset, permission and launcher assertions remain.
  Setup/update source contracts also support the current neutral wizard copy,
  progress API and explicit GET call, while retaining loading order, translation
  refresh, error/redirect behavior and the original update policy. Both Python
  and JavaScript setup/update contract cases were also replayed against exact
  current v16 reference files without changing upstream source.
- JavaScript contracts: **29 tests, all pass**, including duplicate-handler and
  company-filter/clear checks for the new bank selector.
- Full pre-commit passes: whitespace/conflicts, AST, JSON/TOML/YAML, debug statements,
  Ruff, Prettier and ESLint. Hooks now use Python 3.14 and the available Node runtime;
  the existing About namespace declaration is scoped to its JavaScript file.

## Compatibility corrections from real renders

The supplied HTML layouts and first margin rule were preserved. Runtime-driven
changes add immutable bank data, bundle licensed Inter fonts, omit a URL format
hint corrupted by native URL expansion, and correct native PDF wrapper padding /
long-registration footer sizing. The native suite prevents font substitution and
physical footer clipping regressions. Offline simulated footers alone did not
exercise that native wrapper.

## Deployment and reviewer checks

Staging was backed up. Both staging and the isolated test site migrated, the app
build passed after a memory check (1.6 GiB available RAM plus 3.1 GiB free swap),
and web plus all three workers restarted successfully. Both caches were cleared.
Heavy Bench migration/build operations were sequential; integration tests ran only
on the isolated test site. No demo financial record was edited by this feature.

Staging metadata shows six active managed formats with eligible defaults selected.
A second installer call makes no managed-record/default changes. Existing custom
formats remain available. Synthetic unpaid demo invoice PDFs in both languages
embed Inter, retain literal `Nr.` labels and decode to the expected holder, IBAN,
amount and invoice reference. The long company footer remains within the physical
page. The supplied margins can produce a continuation page for a long payment /
company block; no content is discarded to force one page.

CI runs both offline suites and fresh isolated native print installations on two
version pairs: the supported release tags (runtime 16.36.1 / business modules
16.37.0, matching the installed source exactly) and the current v16 branches.
The full existing Core Python/JavaScript contracts run on the supported pair.
Remote run status is reported in the PR and is not inferred from local results.

The current v16 print suite passed, but the wider Core desktop contracts revealed
upstream sidebar/launcher API changes outside this print task. The current-version
job certifies the print module; it does not certify all existing Core desktop
adapters against a platform upgrade. Those require a separate compatibility pass.
No existing desktop assertions are removed or relaxed to hide those changes.
The native fixture setup also supports a site before the setup wizard has run:
missing warehouse type, UOM, address template, accounting party types and root
groups are created through native controllers inside the rolled-back test
transaction. Batch support and repeated invoice-item rows are enabled only for
that test transaction. Dunning fixtures copy the full authoritative payment schedule.
Cancellation tests check immutable data on both v16 endpoint implementations:
older payload validation rejects the change; the current endpoint reloads the saved
document and cancels that unchanged document. Direct document cancellation must
reject a changed snapshot in either version.
The native CI job uploads PDFs rendered exclusively from synthetic test records
as `reybill-print-pdfs-supported` and `reybill-print-pdfs-current` for reviewer comparison.
The reviewer still performs the user-guide browser/physical-print and banking-app
smoke checks. No banking transfer, release tag or published release was created.
