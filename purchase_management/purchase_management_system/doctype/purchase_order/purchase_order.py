# Copyright (c) 2026, Admin and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class PurchaseOrder(Document):
    def on_submit(self):
        stock_data = []

        for item in self.items:
            stock_data.append({
                "item": item.item,
                "quantity": item.quantity,
            })

        frappe.enqueue(
            "purchase_management.api.bulk_stock_update",
            queue="long",
            data=stock_data,
        )

    def on_cancel(self):
        for item in self.items:
            frappe.db.sql("""
                UPDATE `tabItem`
                SET current_stock = current_stock - %s
                WHERE name = %s
            """, (item.quantity, item.item))