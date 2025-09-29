import frappe
from erpnext.accounts.doctype.sales_invoice.sales_invoice import SalesInvoice as BaseInvoice

original_before_submit = BaseInvoice.before_submit  

def new_before_submit(self, *args, **kwargs):
    frappe.msgprint(f"Monkey patch test: Invoice {self.name}")
    return original_before_submit(self, *args, **kwargs)  

BaseInvoice.before_submit = new_before_submit  
