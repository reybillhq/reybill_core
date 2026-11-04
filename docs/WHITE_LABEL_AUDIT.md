# ReyBill white-label audit — v1.0.0 stable base

Audit date: 2026-10-04. Site: `reybill.localhost`. Installed source: Frappe 16.36.1 and ERPNext 16.37.0.

## 2026-11-04 v1.3.2 addendum — CORE-008–011

The site now also has standalone `crm` 1.92.0. The **historical** statement below
that no separate CRM app is installed describes the original audit only.
[CRM_INTEGRATION_AUDIT.md](CRM_INTEGRATION_AUDIT.md) inventories its Desktop,
registry, workspace, frontend, About, Help, PWA and logo identities and assigns
future branding ownership to the separate ReyBill Sales project. Core does not
rebrand that application here. The Core v1.3.2 release suppresses only upstream
update-announcement RPCs and hides the verified ERPNext legacy CRM from navigation
without rewriting saved layouts or settings. Authenticated acceptance remains
pending where not independently verified; GitHub publication does not approve
general customer production deployment.

## v1.0.0 release addendum

The approved current base reports **ReyBill Core 1.0.0** in the ReyBill-owned
About dialog. Package versioning also updates owned branding asset cache keys.
The Desk logo now uses the approved `.navbar-home img` 150px height and automatic
width rule; native navbar height and existing black/white theme switching remain
intact. The known 390px Search wrapping and 390px/430px transparent logo overlap
are preserved and recorded in the [release validation](validation/v1.0.0/RELEASE_VALIDATION.md).
Saved Desktop layouts are neither reset nor modified for this release.

The inventories and v0.0.4 findings below remain historical evidence. Outstanding
customer surfaces and classifications are unchanged; promotion to a stable base
does not authorize further white-label changes. In particular, the authenticator
issuer remains **Frappe Framework — NEEDS REVIEW**.

## Scope and evidence (historical v0.0.4)

This is an inventory, not authorization to implement all remaining surfaces. The v0.0.2 and v0.0.3 milestones supplied Desktop/menu naming, CRM sidebar presentation, removal of the external CRM promotion, and a ReyBill-owned About dialog. The approved v0.0.4 milestone adds native authentication-screen branding, a ReyBill favicon, display app names and an official animated SVG splash with static fallback. Website Settings' `app_name`, `app_logo`, `favicon`, `splash_image`, and System Settings' display `app_name` are persistently updated. The explicitly approved Desktop addition sets native icon/layout indices, Home/CRM/Support default visibility and the removed ReyBill record's artwork URL; all other record fields remain intact. Core source, Workspace/Navbar records, app metadata, authentication configuration, workflows, permissions and routes remain untouched. The final navbar logo uses native Frappe sizing with ReyBill source switching only. No general color/layout redesign or animation dependency is included. ReyBill Core reports version 0.0.4.

The original source-scan inventory covers both installed repositories, including templates, Python, JavaScript, JSON, development examples and localization catalogs. It searches `Frappe`, `Frappe Framework`, `Frappe Support`, `ERPNext`, and vendor URLs. It excludes Git internals, dependencies, generated bundles/source maps, ignored files and binary assets. The CSV snapshots retain their historical classifications; the surface tables below record subsequent implementations and discoveries. Image branding is inspected separately through configured asset paths and browser screenshots.

[WHITE_LABEL_SOURCE_INVENTORY.csv](WHITE_LABEL_SOURCE_INVENTORY.csv) contains every matching source line from that scan, with its path, line number, matched terms, classification and rationale. There are 10,092 matching lines: 21 **SAFE TO WHITE-LABEL**, 5,614 **INTERNAL — DO NOT TOUCH**, and 4,457 **NEEDS REVIEW**. The line classifications are conservative: untranslated catalog entries, unfamiliar messages, external-service names and vendor links remain review candidates rather than being assumed safe. A line may contain multiple occurrences; the inventory groups these at their source location. It does not copy full source lines or credentials.

Lowercase Python imports, app IDs, database names, asset namespaces, routes and API paths are technical identifiers, regardless of whether a textual scan matches them. The inventory does not authorize renaming them. A safe visible caption and an internal record key can have identical text; only the rendered caption is a white-label candidate.

The live database inspection covered 35 Desktop Icons, 19 Workspaces, 32 Workspace Sidebars, 5 Navbar Items, 13,760 DocFields, 43 Print Formats, 1 Email Template, 4 Notifications, 1 Website Theme, and the Website/System/Navbar settings. There were no Web Page or Letter Head records. Sent emails, historical notification logs, transaction contents, attachments and generated historical PDFs were not inspected. Their branding can depend on user-authored content and cannot be inferred from current templates alone.

[WHITE_LABEL_SITE_INVENTORY.csv](WHITE_LABEL_SITE_INVENTORY.csv) identifies 32 matched site field entries, including the Framework caption and the two application-name settings. Entries record brand terms and schema/record references, not account secrets or email bodies.

The CSV inventories are the original v0.0.2 scan snapshots. The tables below add the current milestone's findings and approved presentation decisions; the source inventories do not imply that upstream files were edited. Runtime installed app IDs are still `frappe`, `erpnext`, and `reybill_core`. A separate `crm` app is not installed on this development site.

## Classification

- **SAFE TO WHITE-LABEL**: customer-facing presentation can be adapted through supported settings or app extensions while preserving its underlying identity and behavior.
- **INTERNAL — DO NOT TOUCH**: technical identity, route, relationship, source identifier, protocol, migration key, diagnostic identifier, or source attribution that must remain intact.
- **NEEDS REVIEW**: ambiguous context, third-party service identity, external destination, attribution, authentication identity, or content requiring a separate decision.

## Desktop, workspace, launcher and search

| Surface / occurrence | Evidence and live state | Classification | Current outcome / next decision |
| --- | --- | --- | --- |
| Desktop `Framework` caption | `frappe/frappe/desktop_icon/framework.json`; live name and label `Framework`, visible, fallback link `/desk/build` | SAFE TO WHITE-LABEL | Displays **ReyBill Work** through `__()`. The internal name, original label, visibility, children and target remain intact. |
| Framework app folder | `frappe/frappe/desk/page/desktop/desktop.js`, `DesktopIcon.setup_click()` | SAFE TO WHITE-LABEL | Native click opens its child-icon folder when children exist; its translated title is **ReyBill Work**. It is not forced into a different navigation mode. |
| `ERPNext Settings` caption | `erpnext/erpnext/desktop_icon/erpnext_settings.json`; live visible icon links to the existing Workspace Sidebar | SAFE TO WHITE-LABEL | Displays **ReyBill Settings**. The native first sidebar destination is Global Defaults. |
| `ERPNext` app caption | `erpnext/erpnext/desktop_icon/erpnext.json`; live standard record is already hidden | SAFE TO WHITE-LABEL | Exact display mapping is **ReyBill**. The record stays hidden; no new item is created. |
| `Frappe Framework` app title | `frappe/frappe/hooks.py:6`; no separate live Desktop Icon under this name | SAFE TO WHITE-LABEL | Exact translated Desk display is **ReyBill Framework** wherever this title passes through `__()`. |
| Workspace/sidebar title `ERPNext Settings` | `erpnext/erpnext/workspace_sidebar/erpnext_settings.json`; Workspace label/title and sidebar title exist on site | SAFE TO WHITE-LABEL | Existing translated captions inherit **ReyBill Settings**; stored names/titles and sidebar lookup keys stay unchanged. |
| CRM and other ERPNext sidebar app subtitle `ERPNext` | `sidebar.js:43`, `choose_app_name()` takes `boot.app_data[].app_title`; `sidebar_header.html:19` inserts `header_subtitle` without `__()` | SAFE TO WHITE-LABEL | Displays **CRM / ReyBill**, and equivalent ERPNext subtitles display **ReyBill**. A native `sidebar_setup` event adapter calls the original instance method, then maps only its display subtitle before header rendering. `app_title`, `app_name`, modules, workspace keys, routes and `frappe.current_app` are retained. |
| External CRM promotion `Switch to Frappe CRM` | `sidebar.js:98`, `get_crm_banner()` generates an external `frappe.io/crm` banner for module `CRM`, normally for System Managers with product suggestions enabled | SAFE TO WHITE-LABEL | Removed from the banner model before native rendering. No CSS hiding, database deletion, app uninstall or module alteration. The global **Disable Product Suggestion** setting is not changed because it also suppresses unrelated Helpdesk suggestions. |
| Installed CRM switch `Switch to CRM` / tooltip `Open Frappe CRM` | The same method checks `boot.apps_data.apps` for internal app ID `crm` and its configured route; marks the banner `is_internal` | INTERNAL — DO NOT TOUCH / NEEDS REVIEW | Native installed-app navigation remains available if that app is installed. Its product-specific tooltip needs review in that environment. This branch is covered by a native-source regression test; no separate CRM app is installed locally for an end-to-end switch test. |
| Sidebar boot app title `ERPNext` | `boot.py:203` and `desktop.js:41` use app titles in app resolution as well as presentation | INTERNAL — DO NOT TOUCH | App metadata is deliberately not relabeled. Only `sidebar.header_subtitle` changes. Native CRM workspace switching and route resolution remain intact. |
| Workspace names, `link_to`, `parent_icon`, sidebar map keys | Desktop and sidebar JSON plus `desktop_icon.py`, `desktop.js`, `sidebar.js`; parent groups include `Framework` and `ERPNext` | INTERNAL — DO NOT TOUCH | Original keys retained. Relabeling records would risk routing, role filtering, child grouping and saved layouts. |
| App launcher and app switcher titles | `frappe/frappe/apps.py`, `boot.py`, app `add_to_apps_screen` hooks; Desk menu uses translated display labels | SAFE TO WHITE-LABEL | Desk translated exact labels use the mappings. Server-rendered launcher responses and other app entry points are separately scoped; no global app metadata override was added. |
| App IDs, launcher routes and permissions | `apps.py`, `get_default_path()`, `get_route()`, app permission hooks | INTERNAL — DO NOT TOUCH | `frappe`, `erpnext`, app targets, default-app IDs and permission methods remain unchanged. |
| Search/command palette results | `frappe/frappe/public/js/frappe/ui/toolbar/search_utils.js`, `awesome_bar.js`; Desktop Icon metadata supplies label and target | SAFE TO WHITE-LABEL | Results rendered through `__()` inherit exact caption mappings. Raw search response keys, record names and commands stay original. Additional untranslatable result types need separate review. |
| Search/API payload identifiers | Awesome Bar item type `Desktop Icon`, DocType/report/page identifiers, method paths | INTERNAL — DO NOT TOUCH | No response-key or command rewrites. |
| CRM and Support workspace notices | Live Workspace `CRM.content` references **Frappe CRM**; `Support.content` references **Frappe Helpdesk**. Shipped workspace JSON contains deprecation notices. | NEEDS REVIEW | These identify other products and their destinations. They remain unchanged. |

## Profile, Navbar/Help and About

| Surface / occurrence | Evidence | Classification | Current outcome / next decision |
| --- | --- | --- | --- |
| Desktop profile `About` | `desktop.js`, `DesktopPage.setup_avatar()` | SAFE TO WHITE-LABEL | **About ReyBill** now calls `reybill.about.show()` from the scoped Desktop menu adapter. Other native profile callbacks remain unchanged. |
| Desktop profile `Frappe Support` | Same native method opens `https://support.frappe.io/help` | SAFE TO WHITE-LABEL | **ReyBill Support**, opening the centralized ReyBill destination in a new tab. |
| Equivalent Help/Navbar items | `SidebarHeader.get_help_siblings()` reads `boot.navbar_settings.help_dropdown`; Help model is created for every sidebar | SAFE TO WHITE-LABEL | **About ReyBill** selects the ReyBill-owned dialog through the copied standard Navbar Action. **ReyBill Support** uses the centralized destination and native external-URL new-tab behavior. Stored child names, actions, conditions, visibility and sync keys remain untouched. |
| Other menu actions | Edit Profile, Toggle Theme, Reset Desktop Layout, Logout, Keyboard Shortcuts and System Health | INTERNAL — DO NOT TOUCH | Original behavior, routes, callbacks, conditions and order retained. |
| Standard About title and invocation | `toolbar.js:262` calls `frappe.ui.misc.about()`; `about.js` constructs the framework dialog titled `About` | SAFE TO WHITE-LABEL | Customer About menu entries now open the separate ReyBill-owned dialog titled **About ReyBill**. Both original framework functions remain intact; no global function override. |
| Frappe wordmark and image alternative text | Standard About uses `/assets/frappe/images/frappe-comp-logo.svg`, `alt="Frappe"` | SAFE TO WHITE-LABEL | Absent from the customer dialog. The official black ReyBill SVG is used on the light background; the supplied white SVG is selected for dark backgrounds. Original logo files remain byte-for-byte unchanged, without CSS recoloring. |
| `Frappe Framework Version` heading | Standard `about.js:35`; exact phrase includes `Version` | SAFE TO WHITE-LABEL | Customer dialog shows **Version / ReyBill Core 0.0.4**, sourced from the actual Core package version. It makes no claim that ERPNext or Frappe has that version. |
| Technical framework version `frappe: …` | Standard About version row, `boot.versions` and `frappe.utils.change_log.get_versions` | INTERNAL — DO NOT TOUCH | Omitted from customer About presentation. Truthful framework/version data remains intact in boot and the diagnostic API; authorized administrators retain diagnostic access. |
| About installed-app names, ERPNext title/logo and `erpnext: …` version | Standard About uses version metadata for app titles, icons, IDs and versions | SAFE TO WHITE-LABEL / INTERNAL — DO NOT TOUCH | Customer **Installed Applications** lists **ReyBill** and **ReyBill Core**, only when the corresponding technical app IDs are installed. The original app/version map and technical IDs are not deleted or falsified. |
| About Website, Source Code and Forum links | Standard destinations: `https://frappe.io/`, `https://github.com/frappe`, `https://discuss.frappe.io` | SAFE TO WHITE-LABEL | No such links or icons in customer About. Its single website link reuses `branding.SUPPORT_URL`. Upstream links and license/copyright material remain in the original source. |
| About Cloud support block | Conditional `frappe.boot.is_fc_site`; **Frappe Support**, **Visit Frappe Support Portal**, `https://frappecloud.com/support` | SAFE TO WHITE-LABEL / NEEDS REVIEW | Not included in customer About. The original Cloud support implementation, hosting diagnostics and configuration remain intact; this site is not a Cloud validation environment. |
| About Cloud update link | Standard `about.js`: conditional Frappe Cloud dashboard link | NEEDS REVIEW | Not included in customer About. No hosting/update service or original function was modified. |
| About footer copyright | Standard `© Frappe Technologies Pvt. Ltd. and contributors` | SAFE TO WHITE-LABEL | Customer About displays **© ReyBill Ltd** as explicitly requested. Original framework copyright, licenses and source attribution are preserved. |
| Copy App Versions and per-app copy behavior | Original `about.js`, `frappe.utils.change_log.get_versions` | INTERNAL — DO NOT TOUCH | Customer dialog does not offer vendor/version copying. Original diagnostic API, branch/version metadata and framework About copy implementation remain available and unchanged. |
| Contextual Help documentation | `SidebarHeader.get_custom_help_links()` prepends route-specific documentation; ERPNext `public/js/help_links.js` uses `erpnext.com/docs` destinations | NEEDS REVIEW | Contextual links remain intact. Only the two approved standard Help entries are adapted; Keyboard Shortcuts and System Health retain their original callbacks/routes. |

No dedicated About replacement hook was found in the installed source. The ReyBill-owned dialog is selected through the supported Navbar Action configuration in copied boot data and the scoped Desktop page adapter, without editing `frappe.ui.misc.about` or `show_about`. It reuses the native Dialog and general About styles. The native wordmark class with its dark-mode inversion is deliberately not applied to the official logo. Static official files and native SVG splash behavior are documented in [BRANDING_ASSETS.md](BRANDING_ASSETS.md).

## Login, titles, logos and authentication

| Surface / occurrence | Evidence and live state | Classification | Next decision |
| --- | --- | --- | --- |
| Login product name and logo | `www/login.py`, `www/login.html`; `get_app_logo()` prioritizes Website Settings, Navbar Settings and `app_logo_url` hooks | SAFE TO WHITE-LABEL | Website/System display names are **ReyBill**. Shared Login sections use the official black SVG. The scoped late context supplies **Login - ReyBill** and logo-only sizing CSS; native forms, redirects, methods and social-provider configuration remain intact. Adding a third `app_logo_url` hook was avoided because this installed implementation selects fallback hooks specially when there are exactly two. |
| Browser/page titles | `www/desk.py`, `www/desk.html`, `BaseTemplatePage.set_title_with_prefix()`, `frappe.utils.set_title()` | SAFE TO WHITE-LABEL | Initial Desk HTML is **ReyBill**; native routed titles remain **Desktop**, **CRM Dashboard**, **Customer**, **Sales Invoice**. The installed **Accounting** Desktop item is a folder: its dialog title remains **Accounting** and the tab stays **Desktop**, rather than inventing a new Accounting route. No global text replacement or title-prefix setting is applied. Reset retains **Set Password**; Complete Signup retains its native title. |
| Website and Desk favicon | `Website Settings.favicon`, `templates/base.html`, `www/desk.html`, `Application.set_favicon()` | SAFE TO WHITE-LABEL | The original black ReyBill PNG is configured through the supported setting and scoped Desk/auth context. Native link markup uses `image/x-icon`; the served asset is verified as `image/png` with the original PNG signature, without conversion. Desk retains the configured href across workspace/list/form navigation. |
| Initial Desk splash and loading fallback | `templates/includes/splash_screen.html`, `desk.js` `Application.make_page_container()` | SAFE TO WHITE-LABEL | App-local Jinja include uses the supplied animated SVG and official static logo matched to the existing Desk theme (black/light, white/dark; Automatic uses native picture/media selection). `.centered.splash` remains native, and Frappe removes it normally. No animation dependency, route override, minimum duration or readiness override. Motion preference, failed animation/script loading and JavaScript-disabled rendering retain static ReyBill branding. |
| Successful Login transition splash | Native `templates/includes/login/login.js` embeds the splash include in `document.body.innerHTML` before redirecting | SAFE TO WHITE-LABEL | Static ReyBill markup is used during this brief transition. Only Desk HTML emits the external component script, preserving native Login JavaScript parsing and redirects. |
| Desktop tile artwork | Standard Desktop Icon image values can reference `/assets/frappe` or `/assets/erpnext` | NEEDS REVIEW | Tile labels were adapted in earlier milestones; individual tile artwork is outside the Login/favicon/splash rollout and remains unchanged. |
| Forgot Password | Native Login `#forgot` section, same `logo_section` macro and reset API | SAFE TO WHITE-LABEL | Official black logo, ReyBill favicon and Login title. Native email validation and generic anti-enumeration response retained; no reset email templates are rewritten. |
| Reset Password | `www/update_password.py` uses `get_app_logo()`; `www/update-password.html` retains native password policy, strength and confirmation UI | SAFE TO WHITE-LABEL | Official black logo and ReyBill favicon. Native title **Set Password**, token validation, strength checks and password-update endpoint preserved. |
| Signup / Complete Signup | Native Login `#signup` and `www/complete_signup.html` | SAFE TO WHITE-LABEL | Shared signup logo and supported Website Settings identity are branded; signup remains disabled on this site. Complete Signup uses the new favicon/context, without replacing its native form/template. Its discovered default **Powered by ERPNext** footer is adapted through the native `footer_powered` context field to **Powered by ReyBill**, using the centralized owned URL. Explicit custom footers and site-wide footer configuration are preserved. An actual enrollment is not exercised while signup is disabled. |
| 2FA / verification presentation | Native Login `request_otp()`, `continue_otp_app()`, `continue_sms()`, `continue_email()` | SAFE TO WHITE-LABEL / NEEDS REVIEW | Native verification UI has generic copy and retains ReyBill tab identity. No 2FA method, issuer, enrollment, SMS prompt or mail template is changed. The site has 2FA disabled; browser validation renders the native OTP UI without enabling authentication features. |
| Email-link Login | Native shared Login logo macro; `www/login.py:149` reads Website/System display app name | SAFE TO WHITE-LABEL | Visible email-link section inherits the black logo and **Login - ReyBill**. Native login-link email subject/app-name arguments now receive **ReyBill** through supported settings; no authentication tokens or mail delivery behavior are altered. |
| PWA / app metadata | Inspected Frappe/ERPNext `public`, `templates`, `www` sources and native Desk head | NEEDS REVIEW / INTERNAL — DO NOT TOUCH | Desk declares mobile-web-app capability/status-bar/theme metadata. No separate manifest, Apple touch-icon or service-worker reference was found in those inspected source surfaces. No PWA asset or theme-color change is made; this does not establish coverage of third-party apps or hosting-injected metadata. |
| Asset namespaces and filenames | `/assets/frappe`, `/assets/erpnext`, bundle names and image paths | INTERNAL — DO NOT TOUCH | Changing the visible graphic does not require renaming existing technical asset references. |
| OTP issuer default `Frappe Framework` | `System Settings.otp_issuer_name`, JSON default at `system_settings.json:382` | NEEDS REVIEW | Explicitly preserved in this milestone. This is the issuer shown in authenticator apps, not a Desktop caption. Existing enrollments and re-enrollment implications need explicit review. |
| Social Login Provider `Frappe` | Live `Social Login Key.social_login_provider` options | NEEDS REVIEW | Identifies an OAuth provider and participates in provider configuration. Do not rename the stored option. |

## Setup, settings, notifications and errors

| Surface / occurrence | Evidence | Classification | Next decision |
| --- | --- | --- | --- |
| Setup Wizard `Starting Frappe ...` | `frappe/frappe/desk/page/setup_wizard/setup_wizard.js:315` | SAFE TO WHITE-LABEL | Longer phrase remains unchanged. Site has setup complete; wizard was not restarted. |
| ERPNext setup sample blog | `erpnext/erpnext/setup/setup_wizard/data/sample_blog_post.html` | SAFE TO WHITE-LABEL | Potential generated content, unchanged. No live Web Page records exist. |
| Setup internals | Installer methods, completed-app tracking, company/chart setup and setup routes | INTERNAL — DO NOT TOUCH | No setup lifecycle or business defaults changed. |
| Theme option `Frappe Light` | `frappe/frappe/public/js/frappe/ui/theme_switcher.js:59` | SAFE TO WHITE-LABEL | Remains in the native theme picker. Theme names/stored values and colors are outside this milestone. |
| User onboarding `Welcome to Frappe!` | `user_onboarding.bundle.js` | SAFE TO WHITE-LABEL | Source occurrence remains conditional on onboarding configuration. |
| Item stock description mentioning ERPNext | Live `Item.is_stock_item` DocField description; Item JSON and JS | SAFE TO WHITE-LABEL | Longer explanatory text remains unchanged; only its presentation should change later. |
| `ERPNext User ID` field caption | Live Employee Group Table DocField and shipped JSON | SAFE TO WHITE-LABEL | Caption candidate; `user_id` field and links remain technical. |
| Naming-series help mentioning ERPNext | Live `Document Naming Settings.help_html`; `naming_series.js` | NEEDS REVIEW | Describes dependency-specific variables `.FY.`/`.ABBR.`. Preserve variable syntax and dependency accuracy. |
| SMS settings ERPNext example values | Live `SMS Settings.parameters` description | NEEDS REVIEW | Example parameters can be copied into real provider configurations. No actual gateway parameters changed. |
| Frappe Mail labels and service option | Live Email Account metadata: **Frappe Mail Site**, **Validate Frappe Mail Settings**, service **Frappe Mail** | NEEDS REVIEW | These identify an external service; the service option also drives behavior. Preserve provider identity and stored values. |
| Frappe CRM labels and synchronization notices | Live CRM Settings metadata and `crm/frappe_crm_api.py` | NEEDS REVIEW | External product integration, permission and synchronization semantics remain intact. |
| `Frappe CRM Allowed User` DocType option | Live CRM Settings `allowed_users.options`; core DocType definition | INTERNAL — DO NOT TOUCH | A link target / technical DocType name. |
| Generic ERPNext notification/error prose | Source inventory contains validation, stock, integration and migration messages | NEEDS REVIEW | Review each trigger and whether the name denotes ReyBill presentation or a required dependency/product. No blanket substitution. |
| Current Notification definitions | Four live Notification records scanned; no target brand names found in subject/message fields | SAFE TO WHITE-LABEL | No naming changes needed in these definitions. Historical delivered notifications were not scanned. |
| 404 and server-error pages | `frappe/frappe/www/404.html`, `error.html`; generic Page not found / Server Error text; server error may expose diagnostic details | SAFE TO WHITE-LABEL / INTERNAL — DO NOT TOUCH | Generic error presentation can be branded later; traceback packages/classes and error identifiers remain truthful. |
| Technical headers and diagnostics | `X-Frappe-*`, request IDs, class names, log types and package names | INTERNAL — DO NOT TOUCH | Keep wire protocols and diagnostics intact. |

## Emails, print/PDF, website and footer

| Surface / occurrence | Evidence and live state | Classification | Next decision |
| --- | --- | --- | --- |
| Email masthead name/logo | `frappe/frappe/templates/emails/standard.html`; variables `brand_name`, `brand_logo`, `site_url`; fallback framework logo and website | SAFE TO WHITE-LABEL | Review explicit mail-brand context separately. The template still contains a conditional framework-logo fallback; changing app display settings does not prove every email masthead/footer is branded. Native email-link subjects/app-name arguments inherit ReyBill. No emails were sent during validation. |
| Email sender-name fallback `Frappe` | `Email Account.get_smtp_server`, default sender configuration in `email_account.py` | SAFE TO WHITE-LABEL | Separate sender display from delivery address/provider settings. No account configuration changed. |
| Configured Email Template | One live Email Template inspected; no target terms found in subject/response fields | SAFE TO WHITE-LABEL | No current matching template body. Historical messages and user-authored content remain outside this scan. |
| ERPNext email/footer setup default | `erpnext/erpnext/setup/install.py` defines ERPNext footer HTML | SAFE TO WHITE-LABEL | Installation default does not prove the current site's sent-email appearance. Review actual sender/footer configuration before changing it. |
| Email transport identifiers | `X-Frappe-Site`, SMTP/OAuth settings, Frappe Mail classes | INTERNAL — DO NOT TOUCH | Preserve delivery behavior and provider configuration. |
| Print Format / PDF surfaces | 43 live Print Formats scanned, no target terms in HTML/builder/format-data fields; no Letter Head records | SAFE TO WHITE-LABEL | No matching current print definitions found. Dynamic document content, future letterheads and historical PDFs require separate checks. No transaction was created solely for the audit. |
| PDF renderer | `frappe/frappe/utils/pdf.py`, `FrappePDFKit` and underlying renderer setup | INTERNAL — DO NOT TOUCH | Technical renderer names and behavior remain unchanged. |
| Website powered footer | Frappe `templates/includes/footer/footer_powered.html`: **Built on Frappe**; ERPNext counterpart: **Powered by ERPNext** | SAFE TO WHITE-LABEL | Existing website templates remain. Review supported footer settings/template selection in the next milestone. |
| Website Settings footer and theme | Live footer/copyright strings empty, Website Theme `Standard`; one theme and no Web Pages | SAFE TO WHITE-LABEL | Website display name/logo/favicon/static splash settings are now branded as approved. Footer/copyright/theme configuration remains unchanged; empty settings do not imply every fallback footer is absent. |
| HTML source attribution | `frappe/frappe/templates/base.html` comment `Built on Frappe` | INTERNAL — DO NOT TOUCH | Not rendered customer text; no change needed. |
| `ERPNext Certification` and banking page fallback | `erpnext/erpnext/www/payment_setup_certification.html`; `www/banking.py` | NEEDS REVIEW | Certification may identify an actual service/product. Banking's fallback app caption is a presentation candidate, but both are outside this milestone. |
| Documentation, forum, school, marketplace and issue links | Source inventory; ERPNext setup Help definitions; `help_links.js`, field documentation URLs | NEEDS REVIEW | Preserve useful destinations until ReyBill equivalents or an explicit upstream-link policy exist. |

## Implementation boundaries and validation

The four Desktop mappings are merged into a copy of Desk boot's `__messages`. This is an exact-string display translation, so other Desk captions using the same complete strings inherit the naming. It does not alter substrings such as `Frappe Framework Version`, website settings, server-side `_()` translations, database labels or identifiers. Generic `About` and `Frappe Support` are not globally translated: only the requested menu models are adapted.

The Help/Navbar boot document is copied before changing its requested entries. This avoids modifying the cached standard document or causing standard item sync to create duplicate rows on migration. In this installed v16 implementation, `frappe.sessions.get()` refreshes `navbar_settings` after `extend_bootinfo` (`sessions.py:184`). The supported `update_website_context` hook therefore reapplies presentation to a copy of the final boot context only when the template is `www/desk.html`. This Desk boot adaptation does not modify website boot data. The v0.0.4 context dispatcher additionally handles only native Login, Reset Password and Complete Signup presentation. Only the standard About action `frappe.ui.toolbar.show_about()` is redirected; unrelated custom About actions remain intact. Desktop's native `desktop_screen` event is used through `page_js["desktop"]`; the adapter wraps only the emitted page instance's `setup_avatar`, then changes the current avatar menu's two item models before display. It does not replace DOM text, override the global menu factory, or edit the native About function.

The supported `app_include_js` hook loads the ReyBill dialog and Desk adapter. The native `sidebar_setup` event fires before `prepare()`, SidebarHeader construction and promotional banner rendering. The adapter wraps only that sidebar instance's `choose_app_name` and `get_crm_banner`. It keeps return values, native app selection, installed-app switch links and unrelated banners. These instance methods are installed-v16 contracts, not dedicated public per-product branding hooks; native-source regression tests and live browser checks cover their ordering and behavior. Framework upgrades require rerunning those checks.

The only runtime support destination is defined in `reybill_core/branding.py` as `SUPPORT_URL`; it is exposed through boot to the Desktop adapter, reused for equivalent Navbar Route entries, and used for the ReyBill About website link. Logo URLs and customer app captions are also centralized there. The dialog's version comes from `reybill_core.__version__`; the original `boot.versions` map is untouched. The v0.0.4 setup uses the supported Single-setting API for only the five approved display fields across Website/System Settings, and is idempotent. It deliberately avoids saving all System Settings because their validators can normalize unrelated authentication/password settings. Install/migrate hooks apply branding; setup was executed directly on this already installed site. Cache clearing activates hooks and template changes. No schema migration or asset bundle rebuild is required for these plain app assets.

The frozen v0.0.2 evidence is in [validation/](validation/); new evidence is in [validation/crm-help-about/](validation/crm-help-about/). Reset uses its native callback and page reload while its deletion request is intercepted to preserve the user's saved Desktop Layout. Support popups receive the configured destination with external network requests intercepted. Opening the native theme picker does not save a different theme. Dark-logo verification changes only the temporary page's theme attribute, not the user's saved preference. Logout uses the explicitly approved temporary validation session only.

Core tracked-file fingerprints and site record fingerprints are compared with the pre-validation baseline. ERPNext's pre-existing `banking/yarn.lock` modification is preserved and is unrelated to this milestone. Historical CRM/Help/About checks ran at Core 0.0.2 with focused release checks at 0.0.3. The final milestone reports Core 0.0.4. New evidence is in [validation/login-favicon-splash/](validation/login-favicon-splash/).

## v0.0.4 validation evidence

[Login / favicon / splash validation](validation/login-favicon-splash/README.md) records native password login/reset/logout, redirects, mobile Login, Workspace/list/unsaved-form favicon persistence, native titles, animation playback, reduced motion, JS/network failures, slow animation arrival and cleanup. The secondary guest audit also covers Complete Signup and Not Found. No target vendor text is visible on those inspected authentication/error screens after the scoped footer adaptation. Real 2FA/signup/provider enrollment and delivered emails remain outside the live checks because those features are disabled; no enabling or issuer change is inferred from branding approval. The native reset rate limit reached during repeated testing is documented and was preserved.

Historical site-state exception before the approved Desktop addition: Administrator's saved Desktop Layout was deleted at 03:28:22 site time, as recorded by the native Deleted Document log. No current-milestone setup, context or browser harness caused that deletion. The approved final state uses native defaults with ReyBill removed. Release validation captures and compares current Desktop Icon/Layout, Workspace/Sidebar, Navbar Item and Has Role fingerprints after temporary-user cleanup; no Reset action or saved-layout deletion is tested.

## v0.0.4 additional Desktop requirements

| Surface | Classification | Implementation / remaining state |
| --- | --- | --- |
| Desktop top-left `#brand-logo` uses the framework SVG fallback | SAFE TO WHITE-LABEL | Native Desktop page context reads Navbar Settings separately from Website Settings. A narrowly scoped adapter selects the official black/white ReyBill SVG from central `LOGOS` after native theme resolution and on `desktop_screen`. No icon, dimensions, clicks or surrounding navigation are changed. |
| Removed icon caption ReyBill, internally `ERPNext`, with ERPNext logo artwork | SAFE TO WHITE-LABEL / INTERNAL — DO NOT TOUCH | Change only `logo_url` to the exact supplied `Reybill_desk_icon.png` path, including saved layouts. Internal name, app, label, target, permissions and removed state remain intact. |
| Canonical Desktop order | INTERNAL — DO NOT TOUCH (identifiers); approved presentation order | Native Desktop Icon `idx` fields and saved Desktop Layout JSON indices set the specified order. Home, CRM and Support are visible in the approved default; saved layouts retain their own removal flags. `after_install` / `after_migrate` apply it idempotently after standard imports. Native Reset discards the saved layout and uses these ordered defaults. Normal native editing remains available. |
| Workspace tile | NEEDS REVIEW if requested as a permanent icon | Installed v16 has no Desktop Icon named Workspace. The native Add New Workspace tile is appended after the fifteen icons in edit mode, producing the requested sixteenth position there. It remains native; no new workspace, icon, route or label is invented. The unrelated conditional My Workspaces icon is unchanged. |
| Theme option Frappe Light | SAFE TO WHITE-LABEL (future scope) | Native Toggle Theme dialog still shows this theme label. This addition changes only the navbar image and does not rename unrelated theme choices. |

Live evidence: [Desktop validation](validation/login-favicon-splash/DESKTOP_ADDITIONS.md).
The earlier unchanged-Desktop-record statements describe the original
Login/Favicon/Splash scope. This explicitly approved addition now changes only
native ordering, the three required default visibility flags, the removed
ReyBill artwork and corresponding saved-layout presentation fields.

### Final asset cache invalidation and native navbar sizing

ReyBill-owned asset URLs now use central version/content fingerprints, including
both About/navbar logo variants, authentication logo, favicon, splash assets and
the removed ReyBill artwork. External support links and all standard module icon
URLs remain untouched. All ReyBill navbar sizing CSS and its stylesheet hook
were removed at the final release instruction. Native Frappe Desk/Desktop CSS
controls logo dimensions; the adapter changes only the official black/white
image source. Official artwork bytes and native navbar height are unchanged.
The source/served PNG hashes match, with
exact existing filename `Reybill_desk_icon.png`; its bytes still match the prior
review. See [cache/sizing validation](validation/login-favicon-splash/BRANDING_FIXES.md).
