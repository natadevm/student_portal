
import frappe

def get_context(context):

    context.total_students = frappe.db.count("student")
    
  
    context.total_classes = frappe.db.count("StudentClass")
    
   
    context.classes = frappe.get_all("StudentClass", fields=["name", "class_name"])
    context.teachers= len(frappe.get_all(
        "StudentClass",
        filters={"teacher": ["!=", ""]},
        fields=["teacher"]
    ))
    return context
