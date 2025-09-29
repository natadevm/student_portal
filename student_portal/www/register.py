import frappe

def get_context(context):
    # Disable CSRF check for this page
    frappe.flags.ignore_csrf = True

    # Fetch classes for dropdown
    context.classes = frappe.get_all("StudentClass", fields=["name", "class_name"])

    if frappe.request.method == "POST":
        first_name = frappe.form_dict.get("first_name")
        last_name = frappe.form_dict.get("last_name")
        student_class = frappe.form_dict.get("student_class")
        email = frappe.form_dict.get("email")
        phone = frappe.form_dict.get("phone")
        customer = frappe.form_dict.get("customer")

        # Insert new Student doc
        frappe.get_doc({
            "doctype": "Student",
            "first_name": first_name,
            "last_name": last_name,
            "student_class": student_class,
            "email": email,
            "phone": phone,
            "customer": customer
        }).insert(ignore_permissions=True)

        context.message = f"Student {first_name} {last_name} registered successfully!"

    return context
