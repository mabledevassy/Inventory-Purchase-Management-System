import frappe
from frappe.desk.doctype.notification_log.notification_log import enqueue_create_notification


def check_low_stock():
    items = frappe.db.sql("""
        SELECT name, item_name, current_stock, reorder_level
        FROM `tabItem`
        WHERE current_stock <= reorder_level
    """, as_dict=True)
    user = frappe.session.user or "Administrator"

    if not items:
        frappe.logger("purchase_management").info("check_low_stock: no low stock items found")
        return 0

    created = 0
    for item in items:
        try:
            doc = {
                "subject": "Low Stock Alert",
                "email_content": f"{item.get('item_name')} is low on stock ({item.get('current_stock')})",
                "type": "Alert",
            }
            # enqueue_create_notification handles user mapping and insertion
            enqueue_create_notification(user, doc)
            created += 1
        except Exception:
            frappe.log_error(frappe.get_traceback(), "check_low_stock")

    frappe.logger("purchase_management").info(
        f"check_low_stock: enqueued {created} notifications for user={user}"
    )

    frappe.db.commit()
    return created





@frappe.whitelist()
def bulk_stock_update(data):
    data = frappe.parse_json(data)

    for row in data:
        frappe.db.sql("""
            UPDATE `tabItem`
            SET current_stock = current_stock + %s
            WHERE name = %s
        """, (row.get("quantity"), row.get("item")))

    frappe.db.commit()