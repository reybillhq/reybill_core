const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const read = (name) => fs.readFileSync(path.resolve(__dirname, name), "utf8");
const adapter = read("../reybill_core/public/js/navigation.js");
const sidebar = read(
  "../../frappe/frappe/public/js/frappe/ui/sidebar/sidebar.js"
);
const workspace = read(
  "../../frappe/frappe/public/js/frappe/views/workspace/workspace.js"
);
const plain = (value) => JSON.parse(JSON.stringify(value));
const legacy = {
  app: "erpnext",
  module: "CRM",
  name: "CRM",
  label: "Translated caption",
  public: 1,
  content: "[]",
};
const standalone = {
  app: "crm",
  module: "FCRM",
  name: "Frappe CRM",
  label: "CRM",
  public: 1,
  content: "[]",
};
const rule = {
  app: "erpnext",
  module: "CRM",
  name: "CRM",
  sidebar_key: "crm",
  routes: ["/desk/crm", "/app/crm"],
};

function harness() {
  const calls = [];
  const items = [
    { link_type: "Workspace", link_to: "CRM", label: "Translated" },
    { link_type: "URL", url: "/crm", label: "CRM" },
    { link_type: "DocType", link_to: "Lead", label: "CRM" },
  ];
  const registry = [
    {
      app_name: "crm",
      app_title: "CRM",
      app_route: "/crm",
      workspaces: ["Frappe CRM"],
    },
  ];
  const boot = {
    workspaces: { pages: [plain(legacy), plain(standalone)], has_access: true },
    workspace_sidebar_item: {
      crm: { app: "erpnext", module: "CRM", items: [items[2]] },
      "frappe crm": { app: "crm", module: "FCRM", items: [items[1]] },
      home: { app: "erpnext", module: "Setup", items },
    },
    app_data: registry,
    module_app: { fcrm: "crm", crm: "erpnext" },
    reybill_branding: { legacy_workspace: rule },
  };
  const recent = [
    { route: ["Workspaces", "CRM"], value: "Legacy" },
    { route: ["Workspaces", "crm"], value: "Legacy slug" },
    { route: ["Workspaces", "Frappe CRM"], value: "Standalone" },
    { route: ["List", "Lead"], value: "Existing ERPNext records" },
    { route: "/crm", value: "Standalone portal" },
  ];
  const frappe = {
    boot,
    ui: {},
    views: {},
    router: { slug: (name) => name.toLowerCase() },
    slug: (name) => name.toLowerCase(),
    search: {
      utils: {
        get_recent_pages(...args) {
          calls.push({ receiver: this, args });
          return recent;
        },
      },
    },
    call() {
      assert.fail(
        "Navigation fixtures must never invoke a persistence endpoint"
      );
    },
  };
  const storage = {
    value: JSON.stringify({ Lead: ["CRM"] }),
    getItem() {
      return this.value;
    },
    setItem() {
      assert.fail(
        "The adapter must not rewrite remembered sidebar preferences"
      );
    },
  };
  const context = vm.createContext({ frappe, localStorage: storage });
  vm.runInContext(
    sidebar.slice(sidebar.indexOf("frappe.ui.Sidebar =")),
    context
  );
  vm.runInContext(
    workspace.slice(workspace.indexOf("frappe.views.Workspace =")),
    context
  );
  frappe.ui.Sidebar.prototype.setup = function (...args) {
    calls.push({
      receiver: this,
      args,
      sidebars: Object.keys(frappe.boot.workspace_sidebar_item),
    });
    return "native-sidebar-result";
  };
  const install = () => vm.runInContext(adapter, context);
  install();
  return { frappe, boot, calls, recent, items, registry, install, storage };
}

test("CORE-010 native workspace refresh filters legacy identity before workspace/search maps are built", () => {
  const h = harness();
  const object = Object.create(h.frappe.views.Workspace.prototype);
  object.workspaces = h.boot.workspaces.pages;
  const removed = object.workspaces[0];
  object.setup_pages(h.boot.workspaces.pages);
  assert.deepEqual(Object.keys(h.frappe.workspaces), ["frappe crm"]);
  assert.deepEqual(
    plain(object.workspaces).map((page) => page.name),
    ["Frappe CRM"]
  );
  assert.deepEqual(
    plain(h.boot.workspaces.pages).map((page) => page.name),
    ["Frappe CRM"]
  );
  assert.equal(h.boot.workspaces.has_access, true);
  assert.equal(removed.content, "[]");
  assert.equal(removed.is_editable, undefined);
  assert.equal(h.boot.app_data, h.registry);
});

test("CORE-010 native sidebar setup filters only the verified ERPNext sidebar and workspace links", () => {
  const h = harness();
  const before = plain(h.boot.workspace_sidebar_item);
  const source = h.boot.workspace_sidebar_item;
  const object = Object.create(h.frappe.ui.Sidebar.prototype);
  assert.equal(object.setup("Home", "extra"), "native-sidebar-result");
  assert.equal(h.calls[0].receiver, object);
  assert.deepEqual(h.calls[0].args, ["Home", "extra"]);
  assert.deepEqual(h.calls[0].sidebars, ["frappe crm", "home"]);
  assert.deepEqual(plain(source), before);
  assert.deepEqual(
    plain(h.boot.workspace_sidebar_item.home.items),
    h.items.slice(1)
  );
  assert.deepEqual(
    plain(h.boot.workspace_sidebar_item["frappe crm"]),
    before["frappe crm"]
  );
});

test("CORE-010 sidebar customization rendering preserves nested folders, callbacks and original editor data", () => {
  const h = harness();
  const object = Object.create(h.frappe.ui.Sidebar.prototype);
  const displayed = [];
  object.empty = () => {};
  object.$items_container = {};
  object.add_item = (_container, item) => displayed.push(item);
  object.handle_outside_click = () => {};
  object.edit_mode = false;
  const action = () => "native callback";
  const rows = [
    { label: "Folder", nested_items: [...h.items], onClick: action },
    ...h.items,
  ];
  const before = JSON.stringify(rows);
  object.create_sidebar(rows);
  assert.deepEqual(plain(displayed[0].nested_items), h.items.slice(1));
  assert.equal(displayed[0].onClick, action);
  assert.deepEqual(plain(displayed.slice(1)), h.items.slice(1));
  assert.equal(JSON.stringify(rows), before);
});

test("CORE-010 recent navigation omits legacy workspace history without rewriting history or hiding record/API routes", () => {
  const h = harness();
  const before = JSON.stringify(h.recent);
  const result = h.frappe.search.utils.get_recent_pages("CRM");
  assert.deepEqual(plain(result), h.recent.slice(2));
  assert.equal(h.calls[0].receiver, h.frappe.search.utils);
  assert.deepEqual(h.calls[0].args, ["CRM"]);
  assert.equal(JSON.stringify(h.recent), before);
});

test("CORE-010 foreign owners, translated captions and repeated script loads preserve native contracts", () => {
  const h = harness();
  const setup = h.frappe.ui.Sidebar.prototype.setup;
  const pages = h.frappe.views.Workspace.prototype.setup_pages;
  const recent = h.frappe.search.utils.get_recent_pages;
  h.boot.workspace_sidebar_item.crm.app = "another_app";
  const object = Object.create(h.frappe.ui.Sidebar.prototype);
  for (let i = 0; i < 3; i++) {
    h.install();
    assert.equal(h.frappe.ui.Sidebar.prototype.setup, setup);
    assert.equal(h.frappe.views.Workspace.prototype.setup_pages, pages);
    assert.equal(h.frappe.search.utils.get_recent_pages, recent);
    assert.equal(object.setup("CRM"), "native-sidebar-result");
    assert.equal(h.boot.workspace_sidebar_item.crm.app, "another_app");
  }
});

test("CORE-010 absent policy leaves native rendering data unchanged", () => {
  const h = harness();
  delete h.boot.reybill_branding.legacy_workspace;
  const object = Object.create(h.frappe.views.Workspace.prototype);
  object.workspaces = h.boot.workspaces.pages;
  object.setup_pages(h.boot.workspaces.pages);
  assert.deepEqual(Object.keys(h.frappe.workspaces), ["crm", "frappe crm"]);
  assert.equal(h.frappe.search.utils.get_recent_pages(), h.recent);
});

test("CORE-010 stale remembered CRM sidebar does not break direct record navigation or rewrite preferences", () => {
  const h = harness();
  const object = Object.create(h.frappe.ui.Sidebar.prototype);
  object.all_sidebar_items = h.boot.workspace_sidebar_item;
  const saved = h.storage.value;
  assert.equal(object.resolve_sidebar("Lead", "CRM"), "home");
  assert.equal(h.storage.value, saved);
  assert.equal(object.setup("CRM"), undefined);
  assert.equal(h.calls.length, 0);
  h.boot.workspace_sidebar_item.home.items = [];
  assert.equal(object.resolve_sidebar("Lead", "CRM"), null);
  assert.equal(h.storage.value, saved);
});

test("CORE-010 unrelated native sidebar/editor payload shapes retain their original references", () => {
  const h = harness();
  const editorItems = [{ link_type: "DocType", link_to: "ToDo" }];
  h.boot.workspace_sidebar_item.personal = editorItems;
  const standaloneSidebar = h.boot.workspace_sidebar_item["frappe crm"];
  const object = Object.create(h.frappe.ui.Sidebar.prototype);
  object.setup("Home");
  assert.equal(h.boot.workspace_sidebar_item.personal, editorItems);
  assert.equal(h.boot.workspace_sidebar_item["frappe crm"], standaloneSidebar);
});
