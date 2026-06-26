import customtkinter as ctk
from database.db import get_all_students, add_student, get_all_classes, search_students
from components.data_table import DataTable
from components.form_dialog import FormDialog
from utils.theme import COLORS, FONTS, LAYOUT

class StudentsFrame(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color=COLORS["bg_primary"]) # Consistent bg
        self.setup_ui()
        self.load_students()

    def setup_ui(self):
        # Header/Controls Area
        self.controls = ctk.CTkFrame(self, fg_color="transparent")
        self.controls.pack(fill="x", padx=LAYOUT["card_padding"], pady=LAYOUT["section_gap"])

        # Left: Search
        self.search_entry = ctk.CTkEntry(self.controls, placeholder_text="Search students...", width=300, height=LAYOUT["input_height"])
        self.search_entry.pack(side="left")
        self.search_entry.bind("<Return>", lambda e: self.search(self.search_entry.get()))

        # Right: Add Button
        self.add_btn = ctk.CTkButton(self.controls, text="+ Add Student", command=self.add_student_dialog, 
                                     fg_color=COLORS["accent_blue"], height=LAYOUT["button_height"], font=FONTS["nav"])
        self.add_btn.pack(side="right")

        # Table
        self.table = DataTable(self, columns=[
            {'key': 'roll_no', 'label': 'Roll No', 'width': 100},
            {'key': 'name', 'label': 'Name', 'width': 200}
        ], data=[])
        self.table.pack(fill="both", expand=True, padx=LAYOUT["card_padding"], pady=(0, LAYOUT["card_padding"]))

    def load_students(self):
        data = get_all_students()
        self.table.update_data(data)

    def search(self, query: str):
        data = search_students(query)
        self.table.update_data(data)

    def add_student_dialog(self):
        classes = get_all_classes()
        print(f"DEBUG: Retrieved classes: {classes}")
        
        if not classes:
            print("DEBUG: No classes found.")
            # Replace FormDialog with a message/toast if no classes
            from utils.helpers import show_toast
            # Assuming main app is parent
            show_toast(self.winfo_toplevel(), "Please create at least one class first.", "warning")
            return

        class_options = [{'label': f"{c['name']} - {c['section']}", 'value': c['id']} for c in classes]
        
        fields = [
            {'key': 'name', 'label': 'Full Name', 'type': 'entry', 'required': True},
            {'key': 'roll_no', 'label': 'Roll No', 'type': 'entry', 'required': True},
            {'key': 'class_id', 'label': 'Class', 'type': 'combobox', 'options': class_options, 'required': True},
            {'key': 'parent_phone', 'label': 'Parent Phone', 'type': 'entry', 'required': True}
        ]
        FormDialog(self, "Add Student", fields, self.save_student)

    def save_student(self, data):
        try:
            print(f"DEBUG: Data received in save_student: {data}")
            # Explicitly cast to int as FormDialog might return string
            class_id = int(data['class_id'])
            # We need to fill all fields for add_student
            add_student(
                data['name'], data['roll_no'], class_id, 
                None, None, None, None, data['parent_phone'], None, None, None
            )
            self.load_students()
        except Exception as e:
            print(f"Error saving student: {e}")
            import traceback
            traceback.print_exc()
