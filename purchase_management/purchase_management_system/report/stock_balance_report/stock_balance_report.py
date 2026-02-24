# Copyright (c) 2026, Admin and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    columns = [
        {"label": "Item Code", "fieldname": "item_code", "fieldtype": "Data"},
        {"label": "Item Name", "fieldname": "item_name", "fieldtype": "Data"},
        {"label": "Current Stock", "fieldname": "current_stock", "fieldtype": "Float"},
        {"label": "Reorder Level", "fieldname": "reorder_level", "fieldtype": "Float"},
    ]

    data = frappe.get_all("Item",
        fields=["item_code", "item_name", "current_stock", "reorder_level"]
    )

    return columns, data