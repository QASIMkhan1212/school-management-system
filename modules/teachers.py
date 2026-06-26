import customtkinter as ctk
from database.db import get_all_teachers, add_teacher
from components.data_table import DataTable
from components.form_dialog import FormDialog
from utils.theme import COLORS, FONTS

class TeachersFrame(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.setup_ui()
        self.load_teachers()

    def setup_ui(self):
        self.controls = ctk.CTkFrame(self, fg_color="transparent")
        self.controls.pack(fill="x", pady=10)
        
        self.add_btn = ctk.CTkButton(self.controls, text="+ Add Teacher", command=self.add_teacher_dialog)
        self.add_btn.pack(side="right", padx=10)
        
        self.table = DataTable(self, columns=[
            {'key': 'employee_id', 'label': 'Emp ID', 'width': 100},
            {'key': 'name', 'label': 'Name', 'width': 200}
        ], data=[])
        self.table.pack(fill="both", expand=True)

    def load_teachers(self):
        data = get_all_teachers()
        self.table.update_data(data)

    def add_teacher_dialog(self):
        fields = [
            {'key': 'name', 'label': 'Full Name', 'type': 'entry', 'required': True},
            {'key': 'employee_id', 'label': 'Employee ID', 'type': 'entry', 'required': True},
            {'key': 'phone', 'label': 'Phone', 'type': 'entry', 'required': True}
        ]
        FormDialog(self, "Add Teacher", fields, self.save_teacher)

    def save_teacher(self, data):
        add_teacher(
            data['name'], data['employee_id'], None, data['phone'], None, None, None, None, 0, None
        )
        self.load_teachers()
