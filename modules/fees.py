import customtkinter as ctk
from database.db import get_all_classes, get_class_fees, record_fee_payment, generate_receipt_no
from components.data_table import DataTable
from components.form_dialog import FormDialog
from utils.theme import COLORS, FONTS, LAYOUT
from datetime import date
from utils.helpers import show_toast

class FeesFrame(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        self.setup_ui()
        self.load_fees()

    def setup_ui(self):
        # Header/Controls Area
        self.controls = ctk.CTkFrame(self, fg_color="transparent")
        self.controls.pack(fill="x", padx=LAYOUT["card_padding"], pady=LAYOUT["section_gap"])

        # Left: Class Filter
        self.class_combo = ctk.CTkComboBox(self.controls, values=[f"{c['name']} - {c['section']}" for c in get_all_classes()], 
                                           command=self.load_fees, height=LAYOUT["input_height"])
        self.class_combo.pack(side="left")

        # Table
        self.table = DataTable(self, columns=[
            {'key': 'roll_no', 'label': 'Roll', 'width': 50},
            {'key': 'student_name', 'label': 'Name', 'width': 150},
            {'key': 'fee_type', 'label': 'Type', 'width': 80},
            {'key': 'amount_due', 'label': 'Due', 'width': 80},
            {'key': 'amount_paid', 'label': 'Paid', 'width': 80},
            {'key': 'status', 'label': 'Status', 'width': 80}
        ], data=[], on_edit=self.mark_payment_dialog)
        self.table.pack(fill="both", expand=True, padx=LAYOUT["card_padding"], pady=(0, LAYOUT["card_padding"]))

    def load_fees(self, *args):
        class_str = self.class_combo.get()
        if not class_str: return
        class_id = [c['id'] for c in get_all_classes() if f"{c['name']} - {c['section']}" == class_str][0]
        
        month_year = date.today().strftime('%Y-%m')
        data = get_class_fees(class_id, month_year)
        self.table.update_data(data)

    def mark_payment_dialog(self, fee_data):
        if fee_data['status'] == 'paid':
            show_toast(self.winfo_toplevel(), "Fee already paid.", "warning")
            return
            
        fields = [
            {'key': 'amount_paid', 'label': 'Amount Paid', 'type': 'entry', 'required': True}
        ]
        FormDialog(self, "Mark Payment", fields, lambda data: self.save_payment(fee_data['id'], data))

    def save_payment(self, payment_id, data):
        record_fee_payment(payment_id, data['amount_paid'], date.today().isoformat(), 'cash', generate_receipt_no(), 1)
        show_toast(self.winfo_toplevel(), "Payment recorded successfully!", "success")
        self.load_fees()
