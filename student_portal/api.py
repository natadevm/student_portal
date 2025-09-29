import frappe 
from frappe import _
@frappe.whitelist()
def create_registration_invoice(student):
    student_doc=frappe.get_doc("student",student)
    item=frappe.get_doc("Item","registration")
    #price_set=frappe.get_single("priceset")
    invoice=frappe.get_doc(
        {

        "doctype":"Sales Invoice",
        "customer":student_doc.customer,
       
        "items":
        [
            {"item_code":item.name,
            "qty":1
            #"standard_rate": price_set.price
    
            }
        ],
        "student":student_doc
    })
    invoice.insert()
    invoice.submit()

    payment=frappe.get_doc({
         "doctype": "Payment Entry",
        "payment_type": "Receive",
        "mode_of_payment": "Cash",  
        "paid_to": "Cash - H",  
        "party_type": "Customer",
        "party": invoice.customer,
        "paid_amount": invoice.grand_total,
        "received_amount": invoice.grand_total,
        "references": [
            {
                "reference_doctype": "Sales Invoice",
                "reference_name": invoice.name,
                "total_amount": invoice.grand_total,
                "outstanding_amount": invoice.outstanding_amount,
                "allocated_amount": invoice.outstanding_amount 
            }
        ]
        
    })
    payment.insert()
    payment.submit()
    return _("registration invoice created for {0}").format(student_doc.first_name)
