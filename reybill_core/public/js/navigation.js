/* Filter native navigation inputs; never alter saved layouts or permissions. */
(() => {
	const policy = () => frappe.boot.reybill_branding?.legacy_workspace;
	const select = (items, exclude) => {
		if (!Array.isArray(items)) return items;
		const filtered = items.filter((item) => !exclude(item));
		return filtered.length === items.length ? items : filtered;
	};
	const legacy_page = (page) => {
		const rule = policy();
		return rule && ["app", "module", "name"].every((key) => page[key] === rule[key]);
	};
	const legacy_link = (item) => {
		const rule = policy();
		if (!rule) return false;
		if (["Workspace", "Workspace Sidebar"].includes(item.link_type)) {
			return item.link_to === rule.name;
		}
		return rule.routes.includes((item.url || "").split(/[?#]/)[0]);
	};
	function visible_items(items) {
		if (!Array.isArray(items)) return items;
		const filtered = select(items, legacy_link).map((item) => {
			const nested = visible_items(item.nested_items);
			return nested !== item.nested_items ? { ...item, nested_items: nested } : item;
		});
		return filtered.length !== items.length || filtered.some((item, i) => item !== items[i])
			? filtered
			: items;
	}
	function filter_boot() {
		const rule = policy();
		if (!rule) return;
		const boot = frappe.boot;
		if (Array.isArray(boot.workspaces?.pages)) {
			boot.workspaces = {
				...boot.workspaces,
				pages: select(boot.workspaces.pages, legacy_page),
			};
		}
		if (boot.workspace_sidebar_item) {
			boot.workspace_sidebar_item = Object.fromEntries(
				Object.entries(boot.workspace_sidebar_item)
					.filter(
						([key, row]) =>
							!(
								key === rule.sidebar_key &&
								row.app === rule.app &&
								row.module === rule.module
							)
					)
					.map(([key, row]) => {
						const items = visible_items(row.items);
						return [key, items === row.items ? row : { ...row, items }];
					})
			);
		}
	}
	function adapt(target, method, transform) {
		const native = target?.[method];
		if (!native || native.reybill_navigation_policy) return;
		function presentation(...args) {
			return transform.call(this, native, args);
		}
		presentation.reybill_navigation_policy = true;
		target[method] = presentation;
	}
	adapt(frappe.views?.Workspace?.prototype, "setup_pages", function (native, args) {
		filter_boot();
		this.workspaces = select(this.workspaces, legacy_page);
		args[0] = select(args[0], legacy_page);
		return native.apply(this, args);
	});
	adapt(frappe.ui?.Sidebar?.prototype, "setup", function (native, args) {
		filter_boot();
		const rule = policy();
		if (
			rule &&
			args[0]?.toLowerCase() === rule.sidebar_key &&
			!frappe.boot.workspace_sidebar_item?.[rule.sidebar_key]
		) {
			return;
		}
		return native.apply(this, args);
	});
	adapt(frappe.ui?.Sidebar?.prototype, "resolve_sidebar", function (native, args) {
		filter_boot();
		if (policy()) this.all_sidebar_items = frappe.boot.workspace_sidebar_item;
		const selected = native.apply(this, args);
		const rule = policy();
		if (
			rule &&
			selected?.toLowerCase() === rule.sidebar_key &&
			!frappe.boot.workspace_sidebar_item?.[rule.sidebar_key]
		) {
			// Ignore a stale remembered legacy choice without editing localStorage.
			return (
				this.preferred_sidebars.find(
					(name) => frappe.boot.workspace_sidebar_item[name.toLowerCase()]
				) || null
			);
		}
		return selected;
	});
	adapt(frappe.ui?.Sidebar?.prototype, "create_sidebar", function (native, args) {
		args[0] = visible_items(args[0]);
		return native.apply(this, args);
	});
	adapt(frappe.search?.utils, "get_recent_pages", function (native, args) {
		const result = native.apply(this, args);
		const rule = policy();
		return select(result, (item) => {
			const route = item.route;
			return (
				rule &&
				Array.isArray(route) &&
				route.length === 2 &&
				route[0] === "Workspaces" &&
				[rule.name, rule.sidebar_key].includes(route[1])
			);
		});
	});
})();
