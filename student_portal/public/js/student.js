frappe.ui.form.on('student',{
    refresh(frm){
        frm.add_custom_button(__(
            'create registration'
        ),()=>{
            frappe.call({
                method:"student_portal.api.create_registration_invoice",
                args:{ student :frm.doc.name},
                callback:(r)=>{
                    if(r.message){
                        frappe.msgprint(r.message)
                    }
                }
            })
        })
    }
})