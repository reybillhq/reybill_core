# ReyBill Core v1.3.2 — validation and adoption

Date: 2026-11-04. Assessed development base: 1bea67e, package version 1.3.1.
Approved release: **1.3.2**, using separate feature and version-only commits.
GitHub publication is authorized; authenticated Desk and CRM acceptance remain
pending where not independently verified. Publication does not approve general
customer production deployment. Historical evidence keeps its assessed versions.

## Baseline and integrity

- Locked Frappe 16.36.1 / ERPNext 16.37.0, CRM 1.92.0.
- Native update setting remains 0; no System Settings patch is required or run.
- Existing development site is not disposable and was not reset or migrated.
- Read-only inventory/fingerprints cover Desktop Layout/Icon, Workspaces/Sidebars,
  Singles, CRM Lead/Deal, ERP Lead/Opportunity/Contact/Customer, DocTypes, modules
  and roles. These checks do not export customer row contents.
- All protected app source files and CRM's nine uncommitted compatibility files
  are fingerprinted separately from normal ignored build output.

Release evidence directory: `/tmp/reybill-v132-release/`. Earlier implementation
and activation evidence remains at its actual original paths,
`/tmp/reybill-v140-core-008-011/` and `/tmp/reybill-v140-live-activation/`.
Screenshots and test/browser/cache artifacts belong outside Git. No credentials,
cookies or persisted browser profiles are part of this release.

## Durable tests

- `tests/test_update_policy.py`: real native RPC selection, authenticated-only
  whitelist, fresh/existing no-write behavior, idempotence, preserved shared
  errors/messages and the native setting's background-check side effect.
- `tests/test_crm_navigation.py`: exact ownership, immutable boot/context, native
  permission flags/errors, nested navigation, positive standalone/foreign controls,
  app registry/version/notification preservation and repeated filtering.
- `tests/test_crm_registration.py`: actual installed CRM registration values and
  locked native launcher creation/idempotence/permission-callback recipes, all in
  isolated mocks, not real document saves.
- `tests/navigation.test.cjs`: actual native Workspace/Sidebar methods, refreshed
  maps, nested editor inputs, history preservation, duplicate-load idempotence,
  foreign owners and old remembered sidebar preferences during direct record access.
- Existing `tests/desktop_launchers.test.cjs`: additional native Desktop tests for
  fresh canonical order minus legacy CRM, saved/removed/folder states and standalone
  app identities even when their labels/internal names are CRM.
- Existing migration tests still exercise all eight scenarios, with updated
  presentation expectations only. All saved-layout no-write assertions remain.
- About regression verifies installed CRM stays dynamically listed as 1.92.0,
  with its unchanged CRM-owned title.

## Automated and live evidence boundaries

The release is validated using the complete safe Core Python suite and all
JavaScript contracts, Ruff, ESLint, relevant Prettier, whitespace and syntax checks.
The CRM build uses its existing untouched adapter; dependency upgrades are prohibited.
The final handoff records exact test totals and command results.

Recorded final results: **48 Python tests and 28 JavaScript contracts passed**.
Ruff lint/format, complete Desk/test ESLint, relevant Prettier, JS syntax and
whitespace checks passed. As in prior milestones, the unchanged About file's
runtime `reybill` namespace is declared for that file's lint invocation only.
`bench build --app crm` and `bench build --app reybill_core` both exited 0.
All 152 generated CRM JS/CSS files returned 200 and matched build artifacts.

Real Guest checks: `/crm`, `/crm/leads` and `/crm/deals` return the native 403
permission page with the correct Host header; `/login` returns 200 and `/desk`
redirects to login. Ephemeral Guest-browser login handlers, Forgot Password,
ReyBill logo/favicon and script execution pass with no page errors or failed
requests. No authentication/recovery form was submitted. These checks do not
prove authenticated Desk navigation behavior.

The separately authorized development activation built Core, cleared native site
caches and restarted only the verified development web service. Real Guest-denial
responses from the original RPC URLs identified the selected Core handlers; current
JS assets matched repository bytes and had no duplicate includes. The native
update setting stayed 0 and the weekly background checker remained registered.
This is runtime dispatch evidence, not authenticated visual acceptance. No new
service restart, CRM rebuild or site migration is required just to publish source.

Final live integrity observation: **14 of 15 table fingerprints match** the
initial snapshot, including saved layouts, all navigation/settings records,
DocTypes, modules, roles and the other checked business tables. The single
existing CRM Lead row has a changed checksum with its row count unchanged.
No agent command or test wrote that record; its contents were not exported or
restored. A concurrent live activity cannot be attributed from aggregate hashes
alone. Therefore this handoff does not claim byte identity for every CRM business
row. The exception is recorded outside Git in `concurrent-lead-observation.json`.
All protected app source and CRM's nine compatibility files remain byte-identical.

That observation belongs to the initial implementation run. During the subsequent
authorized activation, all 15 fingerprints matched its fresh baseline, including
the existing CRM Lead. No record was restored to make a comparison pass.

The actual installed site metadata is read without authentication/session creation.
Production asset requests and Guest routing are real HTTP checks. An isolated
navigation projection can use those read-only record identities without becoming
an authenticated boot payload. Neither mocks nor offline fixtures prove authenticated
Leads/Deals/Settings or live Desk visual acceptance.

## Existing-site adoption

There is no configuration/data migration for this policy. Deploy the reviewed Core
code using the site's normal authorized process. Refresh its hook/boot/website
caches and loaded Python workers as required by that deployment. Do not migrate,
reinstall apps, reset Desktop, edit users or set the native disable field to adopt
this release. CRM's frontend compatibility patch remains a separately maintained,
uncommitted dependency outside this Core release. Core does not independently fix
that frontend incompatibility; keep the separately reviewed repair available in
any deployment that requires it.

Typical cache commands, to be used only in an approved deployment:

```sh
bench --site <authorized-test-site> clear-cache
bench --site <authorized-test-site> clear-website-cache
```

Use the deployment's existing process manager for an approved loaded-code refresh;
do not restart shared/production services opportunistically. Open a fresh Desk page
afterward. Stale Python imports/hook caches and an already-open old boot payload
can retain previous behavior until refreshed.

Fresh disposable sites get the same native hook policy when Core is installed,
without a policy-setting write. No installer or migration is executed on
reybill.localhost to simulate that lifecycle.

## Required authenticated acceptance

Use an existing authorized account/session. Do not inject tokens/cookies, create
users, modify permissions or create test customer data to obtain access.

1. Verify the aggregated native overrides resolve the announcement RPC to
   `reybill_core.update_policy.show_update_popup` and workspace refresh to
   `reybill_core.navigation.get_workspaces`. Other apps may add future competing
   hooks, so verify the final selected handlers after normal deployment.
2. Reload Desk: no upstream update-availability announcement. Verify ordinary
   notifications, existing error/security warnings, About actual versions and the
   native release checker remain unchanged. An actual empty announcement queue
   alone is not proof of suppression; automated RPC contracts cover that case.
3. Confirm Desktop, customization and Removed Icons omit only ERPNext's app/name
   erpnext/CRM and CORE-001's redundant Core launcher. Standalone crm/Frappe CRM,
   ReyBill Work and all unrelated modules remain present as permitted.
4. Confirm no legacy CRM workspace/sidebar/menu/history listing is exposed. Check
   workspace refresh, Sidebar edit rendering and old remembered CRM choices.
   Do not click Save merely for visual validation on the existing development site.
5. For persistence acceptance, use an expressly authorized disposable site with
   existing customized test-user layouts. Snapshot them, then reload/logout/login
   and run any separately approved migration there; compare exact saved JSON.
   Do not reset an established site or layout. Native record/API access is allowed
   to remain available; this is navigation policy, not authorization.
6. Sign into standalone /crm normally. Confirm Leads, Deals, Settings/navigation,
   assets, session return routes and console/server errors without creating records.
   The frontend's current upstream labels/logo stay unchanged in this milestone.
7. Confirm no new app registration/icon/redirect exists. Review dynamic About with
   actual installed CRM version. Check native ERP record access and other modules.

Capture screenshots only from the authorized session and keep them outside Git.
Authenticated functional acceptance remains pending these checks. Publishing the
approved GitHub release does not constitute approval for general customer
production deployment.
