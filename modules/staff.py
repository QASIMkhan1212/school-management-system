import customtkinter as ctk
from database.db import get_all_staff, add_staff
from components.data_table import DataTable
from components.form_dialog import FormDialog
from utils.theme import COLORS, FONTS

class StaffFrame(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.setup_ui()
        self.load_staff()

    def setup_ui(self):
        self.controls = ctk.CTkFrame(self, fg_color="transparent")
        self.controls.pack(fill="x", pady=10)
        
        self.add_btn = ctk.CTkButton(self.controls, text="+ Add Staff", command=self.add_staff_dialog)
        self.add_btn.pack(side="right", padx=10)
        
        self.table = DataTable(self, columns=[
            {'key': 'employee_id', 'label': 'Emp ID', 'width': 100},
            {'key': 'name', 'label': 'Name', 'width': 200},
            {'key': 'role', 'label': 'Role', 'width': 150}
        ], data=[])
        self.table.pack(fill="both", expand=True)

    def load_staff(self):
        data = get_all_staff()
        self.table.update_data(data)

    def add_staff_dialog(self):
        fields = [
            {'key': 'name', 'label': 'Full Name', 'type': 'entry', 'required': True},
            {'key': 'employee_id', 'label': 'Employee ID', 'type': 'entry', 'required': True},
            {'key': 'role', 'label': 'Role', 'type': 'entry', 'required': True},
            {'key': 'phone', 'label': 'Phone', 'type': 'entry', 'required': True}
        ]
        FormDialog(self, "Add Staff", fields, self.save_staff)

    def save_staff(self, data):
        add_staff(
            data['name'], data['employee_id'], data['role'], None, data['phone'], None, None, 0, None
        )
        self.load_staff()
