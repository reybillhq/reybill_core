# ReyBill Core v1.3.2 — managed Desk and standalone CRM integration audit

Assessment: 2026-11-04. Development branch `develop`, base
`1bea67e44104ae5b8fd641405bce6e7c664a6892`, assessed at Core **1.3.1**.
The approved release version is **1.3.2**. GitHub publication is authorized;
authenticated acceptance remains pending where not independently verified.
Publication does not approve general customer production deployment.

## Evidence and locked environment

Source inspected in the installed Bench:

| App | Assessed version | Exact assessed commit |
| --- | --- | --- |
| Frappe | 16.36.1 | 97a5dd93ca5883bcc9c4ef9834120c5cba397b67 |
| ERPNext | 16.37.0 | af63cde4941570ec7b9e12422c68302762cfcf91 |
| ReyBill Core | 1.3.1 | 1bea67e44104ae5b8fd641405bce6e7c664a6892 |
| CRM | 1.92.0 | 638bf3db23e7142870819a213368e028866b79b1 |

The Core row records the pre-release assessment, not the final release commit.
The separate version-only release commits set Core to 1.3.2 on both branches.

The read-only live Installed Applications registry also includes
`reybill_equipment_rental` 0.0.1. CRM's nine uncommitted compatibility files are
protected; no dependency installation, source change, stash, reset or publication
in that repository is part of this milestone. The required CRM build regenerates
only its normal ignored assets and Bench translations.

The live navigation/settings inventory used a read-only SQL transaction. It is
record evidence, not an authenticated user's boot/session or browser screenshot.
Business records were fingerprinted without exporting their contents. Native JS
method/permission contracts use isolated fixtures; no live layouts were saved.

## CORE-008 — update-availability announcements

The native trigger is `frappe/public/js/frappe/desk.js:show_update_available`,
which calls `frappe.utils.change_log.show_update_popup` through the standard RPC
dispatcher. The server reads the `changelog-update-info` cache and per-user
notification set, then calls `frappe.msgprint` with `New updates are available`.
This message can contain app titles, release versions and security-fix counts.

The native System Settings Check field `disable_system_update_notification`
exists and defaults to 0. In this exact framework it guards **both**
`show_update_popup()` and the entire `check_for_update()` function. Setting it to
1 would suppress the background release/advisory check too. The live site currently
has 0; this implementation leaves it unchanged.

To satisfy the requirement to preserve administrator update/security monitoring,
Core uses Frappe's supported `override_whitelisted_methods` configuration for
**only** `frappe.utils.change_log.show_update_popup`. Its authenticated replacement
returns no announcement and has no database/cache/settings calls. It does not
replace the shared translator, `msgprint`, errors, notification APIs or JS/CSS.

The native weekly-long scheduled checker, release lookups, security advisory
helpers, update cache, installed versions, changelog feed and About remain native.
No competing override for these two Core RPC mappings was found in the inspected
installed apps' hooks. The separate installed-version changelog popup is not the
update-availability announcement and is unchanged.

### Fresh and existing installations

- Fresh Core installations receive the RPC policy through native installed-app
  hook discovery. No additional provisioning write is needed.
- Existing installations adopt the same hook with the normal code deployment,
  hook/boot cache refresh and loaded-process refresh. No System Settings update,
  fixture import or data migration is required, so no configuration patch is run.
- Boot/migration do not reapply this setting or write a policy marker. The hook
  is idempotent and affects only sites where Core is installed.
- If an administrator previously set the native disabling field to 1, this patch
  respects it. Re-enabling that site's checker would require a separate approved
  settings change; it is not done automatically.

### Administrator security/update review

Keep the existing scheduler and administrator monitoring operational. Review the
native checker result (`changelog-update-info`) through authorized maintenance
tooling, and compare actual installed versions with official release/advisory
pages for frappe/frappe, frappe/erpnext and frappe/crm on GitHub. For example,
`bench --site <authorized-site> execute frappe.utils.change_log.get_versions`
uses the unchanged native version helper. Do not rely on customer popups as the
security maintenance process, and do not run a framework upgrade during review.
Background checks are not proof that a separate monitoring/alert workflow exists;
the ReyBill operator remains responsible for reviewing and acting on findings.

## Exact CRM identities

| Record | ERPNext legacy CRM — hide navigation | Standalone CRM — preserve |
| --- | --- | --- |
| Installed app | erpnext | crm |
| Module Def | CRM, owned by erpnext | FCRM (plus other CRM modules), owned by crm |
| Desktop Icon name | CRM | Frappe CRM |
| Desktop Icon app | erpnext | crm |
| Icon type / target | Link; Workspace Sidebar / CRM | App; External / /crm |
| Parent icon | ERPNext | none |
| Live hidden flag | 0 | 0 |
| Artwork | ERPNext original plus existing Core module artwork | /assets/crm/images/logo.svg |
| Workspace | name CRM, module CRM, app erpnext | name Frappe CRM, module FCRM; stored app empty, native resolution crm |
| Workspace Sidebar | name/title CRM, module CRM, app erpnext | name/title Frappe CRM, module FCRM; stored app empty |

ERPNext sources are `erpnext/desktop_icon/crm.json`,
`erpnext/workspace_sidebar/crm.json` and `erpnext/crm/workspace/crm/crm.json`.
Native `get_workspaces()` fills a missing app from Module Def ownership before
returning its payload. A missing/foreign app or module in an unknown payload is
not enough evidence to suppress a workspace by its caption alone.

## CORE-009 — complete identity/ownership inventory

Paths below are relative to `apps/` unless otherwise stated. “Future Sales” means
the later ReyBill-owned CRM application/fork; this task does not modify it.

| Surface / current branding | Technical identity | Exact source | Core ownership | Future Sales ownership / recommendation |
| --- | --- | --- | --- | --- |
| Native Desktop app caption **Frappe CRM** | Desktop Icon name Frappe CRM, app crm | Native `frappe/.../desktop_icon.py:create_desktop_icons_from_installed_apps`; CRM hooks app_title | No; preserve | Yes; display-label migration owned by CRM, preserve name/app/route and find by app to avoid duplicate launchers |
| Desktop app artwork, magenta upstream logo | same App row, logo_url | `/assets/crm/images/logo.svg`; filesystem `crm/crm/public/images/logo.svg` | No; unchanged | Yes; ship official Sales asset and migrate its owned logo reference |
| Application registry / boot title **CRM** | boot.app_data entry app_name crm | `crm/crm/hooks.py:add_to_apps_screen.title`; `frappe/boot.py:load_desktop_data` | Filter ERP workspace list only; preserve crm registry | Yes; use CRM-owned app display metadata; retain app_name crm |
| `/apps` application launcher **CRM** | registration name crm | `frappe/frappe/apps.py:get_apps`; CRM add_to_apps_screen | No override | Yes; change title/logo through its existing registration without adding a second entry |
| Launcher target **/crm** | registration route, Desktop Icon link | CRM hooks app_icon_route/add_to_apps_screen; native apps.get_route | No; unchanged | Preserve route unless separately approved |
| Package/app display title **Frappe CRM** | app_name crm; __title__; app_title | `crm/crm/__init__.py`, `crm/crm/hooks.py` | No; unchanged | Yes, visible title only; never rename Python package/app ID |
| Desk Workspace **Frappe CRM** | Workspace name Frappe CRM, module FCRM | `crm/crm/fcrm/workspace/frappe_crm/frappe_crm.json` | No; preserved | Yes; display branding only, retain technical record identity and all links |
| Workspace/sidebar title **Frappe CRM** | Sidebar name Frappe CRM; module FCRM | Native sidebar generation from the CRM Workspace | No; preserved | CRM-owned supported label/record adoption; no Core temporary substitution |
| Workspace shortcuts Leads, Deals, etc.; **CRM Portal Page** | CRM Lead / CRM Deal / /crm | CRM Workspace JSON shortcuts and content | No; preserved | Technical targets stay unchanged; future visible captions belong to Sales |
| Desktop customization and Removed Icons **Frappe CRM** | same exact app crm/name Frappe CRM record | Native DesktopPage.prepare and IconsPane | Core only excludes ERP/Core identities; never this row | Same future CRM-owned caption/artwork adoption; preserve user's removed state |
| Permission-based appearance | CRM registration has_permission; Desktop roles | `crm.api.check_app_permission`; native Desktop check_app_permission | No; delegated unchanged | Keep authorization native; visual rename must not grant or revoke access |
| Re-install/migration launcher creation | App icon lookup by app crm | Native get_app_desktop_icon; create_desktop_icons_from_installed_apps | No creation/deletion in Core | Use the existing app record; the native app lookup already prevents a second App launcher |
| CRM frontend sidebar header default **CRM** | brand.name / UserDropdown | `crm/frontend/src/components/UserDropdown.vue`; `src/stores/settings.js`; FCRM Settings.brand_name | No | Prefer existing Brand Settings; live brand_name is empty, so native default is CRM |
| CRM frontend sidebar logo | brand.logo fallback CRMLogo | `src/components/BrandLogo.vue`, `src/components/Icons/CRMLogo.vue`; FCRM Settings.brand_logo | No | Prefer owned brand_logo; upstream Vue fallback also belongs to Sales; current setting empty |
| Browser title **Frappe CRM**, Apple app title | frontend HTML title/meta; pageMeta fallback | `crm/frontend/index.html`; CRM page components | No | Sales-owned HTML/meta defaults; retain native page titles |
| Frontend favicon | FCRM Settings.favicon / frontend assets | settings store and frontend HTML; setting currently empty | No | Prefer Brand Settings; replace remaining static defaults within Sales |
| PWA name **Frappe CRM**, icons and splash images | manifest start_url /crm | `crm/frontend/vite.config.js` manifest; `crm/crm/public/manifest/` | No | Sales-owned manifest/assets and service-worker deployment; keep route |
| Frontend About **Frappe CRM**, upstream logo/copyright | CRM's own AboutModal | `src/components/Modals/AboutModal.vue` | No; Core About is a separate Desk experience | Yes; replace in the Sales project, preserving required license notices in source |
| Frontend About links: Frappe website/GitHub/docs/support | modal links array | same AboutModal.vue | No | Sales-owned customer destinations; do not override globally from Core |
| CRM Help/onboarding logo and upstream docs | CRM HelpModal props and shared Framework UI | `src/components/Layouts/AppSidebar.vue`, linked Framework UI | No cosmetic change | Sales project owns CRM Help configuration and future compatible shared UI |
| Mobile **Frappe CRM mobile** / install surfaces | mobile CTA and PWA | AppSidebar.vue, MobileAppHeader.vue, manifest/HTML | No | Sales-owned copy, app metadata and assets |
| ERP Desk app-switcher entry to CRM | crm registration / native get_apps | Native SidebarHeader and apps.get_apps | Keep unchanged | Future title/logo comes from CRM's registration, not a new Core shortcut |
| About ReyBill installed-app inventory **Frappe CRM 1.92.0** | installed app crm metadata | `reybill_core/about.py` reads CRM hooks/version | Core owns renderer; CRM owns its metadata | Preserve actual version/title now; future CRM title flows dynamically after approved metadata changes |
| Global Desk logo, Help and About ReyBill | ReyBill Core assets/actions | Existing Core hooks/adapters | Yes, existing Desk shell only | No new CRM substitution; no changes in this milestone |
| Guest permission text **Frappe CRM** | /crm server get_context | `crm/crm/www/crm.py`, crm.api.check_app_permission | No | Later CRM-owned message branding; preserve permission behavior |

This records live record identities and source/default branding. Actual
authenticated frontend appearance still requires an authorized browser session.
It does not claim that all conditional/mobile/demo/cloud surfaces were rendered.

## CORE-010 — presentation-only legacy CRM suppression

The existing Desktop exclusion boundary now includes only the verified pair
`(erpnext, CRM)` in addition to CORE-001's `(reybill_core, ReyBill Core)`.
Both Python boot filtering and the existing native Desktop.prepare adapter use
these identities. A standalone or foreign app named/labelled CRM survives.

The new navigation policy filters:

- boot.workspaces.pages and allowed_workspaces (exact name/module/app).
- The verified crm sidebar entry (exact key plus ERPNext app/module ownership).
- References to the unique verified CRM Workspace/Workspace Sidebar and relative
  `/desk/crm` or historical `/app/crm` links in other sidebar navigation trees.
- ERPNext's app_data.workspaces and module-to-workspace navigation candidates.
  Technical app/module identities, versions, app routes and registry entries remain.
- The native get_workspaces RPC response after its own permission checks.
- Runtime workspace/sidebar refresh inputs, editor rendering and recent Workspace
  history results, without editing saved history or preference storage.

The native sidebar resolver trusts old remembered choices before checking
whether the sidebar still exists. The scoped adapter ignores a now-hidden CRM
choice and uses an existing native candidate or no new sidebar, without clearing
localStorage. This protects direct Lead/Opportunity access. It does not redirect
the browser or grant/revoke permissions.

Canonical global Desktop defaults retain their existing native record data and
indices. Fresh rendered lists exclude legacy CRM without reindexing the remaining
icons. Saved order, removed states, folders, children, cached artwork, technical
relationships and opaque layout JSON remain untouched. Backend CRM data, DocTypes,
reports, settings and direct authorized record/API access remain available.

## CORE-011 — validation and outstanding gates

Automated coverage includes exact legacy-vs-standalone identity, fresh/default and
saved-layout rendering, Removed Icons, folders/children, independent users,
idempotence, native registration/permissions, RPC refresh, direct-record stale
preferences, unrelated notifications and dynamic About inventory.

CRM production build succeeds with the existing compatibility adapter. Assets and
Guest routing are checked separately from authenticated UX. Without credentials or
an existing authorized browser session, Leads, Deals, Settings and live Desk visual
acceptance cannot be claimed. No user/session was created or modified to bypass
this limitation. See [validation and adoption](validation/v1.3.2/README.md).

## v1.3.2 release scope and deployment limits

Scope: CORE-008 announcement-only policy, CORE-009 ownership audit, CORE-010
non-destructive legacy navigation exclusion and CORE-011 integration coverage.
No CRM rebranding, new Sales icon or route/permission change is included.
The application version bump to 1.3.2 is a separate metadata-only commit.

The existing candidate was activated on the development site through the normal
cache/process refresh. Effective native RPC dispatch and served assets were
verified; authenticated Desk and CRM visual acceptance remain pending. GitHub
publication is approved separately from general customer production deployment.
Publishing the release requires no new site migration or service restart.

Native method adapters target the locked versions and must be reviewed before any
future Framework upgrade. A competing future RPC override could supersede Core's
policy; review aggregated hooks on deployment. Existing unrelated CRM peer warnings,
large chunks and old shared-UI icon props remain outside this milestone. The
uncommitted CRM compatibility repair requires its own future version-controlled
maintenance workflow. It is not part of this Core release, and Core does not
independently fix CRM's frontend dependency compatibility.
