if (!frappe._reybill_print_bank_accounts_bound) {
	["Sales Invoice", "Sales Order", "Dunning"].forEach((doctype) => {
		frappe.ui.form.on(doctype, {
			setup(frm) {
				frm.set_query("reybill_bank_account", () => ({
					filters: {
						is_company_account: 1,
						company: frm.doc.company,
						disabled: 0,
					},
				}));
			},
			company(frm) {
				if (!frm.doc.docstatus && frm.doc.reybill_bank_account) {
					frm.set_value("reybill_bank_account", null);
				}
			},
		});
	});

	frappe._reybill_print_bank_accounts_bound = true;
}
