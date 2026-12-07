const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

test("bank selectors bind once, filter by company and clear only draft selections", () => {
  const bindings = new Map();
  let registrations = 0;
  const frappe = {
    ui: {
      form: {
        on(doctype, handlers) {
          bindings.set(doctype, handlers);
          registrations++;
        },
      },
    },
  };
  const context = vm.createContext({ frappe });
  const source = fs.readFileSync(
    path.join(__dirname, "../reybill_core/public/js/print_bank_account.js"),
    "utf8"
  );
  vm.runInContext(source, context);
  vm.runInContext(source, context);
  assert.equal(registrations, 3);
  for (const handlers of bindings.values()) {
    let query;
    const changes = [];
    const frm = {
      doc: {
        company: "Company A",
        docstatus: 0,
        reybill_bank_account: "old-bank",
      },
      set_query(field, callback) {
        assert.equal(field, "reybill_bank_account");
        query = callback;
      },
      set_value(field, value) {
        changes.push([field, value]);
      },
    };
    handlers.setup(frm);
    assert.deepEqual(JSON.parse(JSON.stringify(query().filters)), {
      company: "Company A",
      is_company_account: 1,
      disabled: 0,
    });
    handlers.company(frm);
    assert.deepEqual(changes, [["reybill_bank_account", null]]);
    frm.doc.docstatus = 1;
    handlers.company(frm);
    assert.equal(changes.length, 1);
  }
});
