from erpnext.accounts.doctype.sales_invoice.sales_invoice import SalesInvoice 
import frappe

class SalesInvoice(SalesInvoice):
    def before_submit(self):
        super().before_submit()  # keep the original logic
        frappe.msgprint(f"this overide by haron Invoice: {self.name}")
