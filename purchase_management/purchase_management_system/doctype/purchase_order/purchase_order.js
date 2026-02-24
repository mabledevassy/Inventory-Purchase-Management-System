// Copyright (c) 2026, Admin and contributors
// For license information, please see license.txt

frappe.ui.form.on("Purchase Order Item", {
    quantity(frm, cdt, cdn) {
        calculate_amount(frm, cdt, cdn);
    },
    rate(frm, cdt, cdn) {
        calculate_amount(frm, cdt, cdn);
    }
});

function calculate_amount(frm, cdt, cdn) {
    let row = locals[cdt][cdn];
    row.amount = row.quantity * row.rate;
    frm.refresh_field("items");

    let total = 0;
    frm.doc.items.forEach(function(d) {
        total += d.amount;
    });

    frm.set_value("total_amount", total);
}