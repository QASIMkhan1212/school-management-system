import customtkinter as ctk
from database.db import get_all_classes, add_class, delete_class, get_subjects_by_class
from components.form_dialog import FormDialog
from utils.theme import COLORS, FONTS

class ClassesFrame(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.setup_ui()
        self.load_classes()

    def setup_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Left Panel (Classes)
        self.classes_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_card"])
        self.classes_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        ctk.CTkLabel(self.classes_frame, text="CLASSES", font=FONTS["heading_md"]).pack(pady=10)
        ctk.CTkButton(self.classes_frame, text="+ Add Class", command=self.add_class_dialog).pack(pady=10)
        
        self.classes_list = ctk.CTkScrollableFrame(self.classes_frame, fg_color="transparent")
        self.classes_list.pack(fill="both", expand=True)
        
        # Right Panel (Subjects)
        self.subjects_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_card"])
        self.subjects_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        
        ctk.CTkLabel(self.subjects_frame, text="SUBJECTS", font=FONTS["heading_md"]).pack(pady=10)
        
        self.selected_class_id = None
        self.subjects_list = ctk.CTkScrollableFrame(self.subjects_frame, fg_color="transparent")
        self.subjects_list.pack(fill="both", expand=True)

    def load_classes(self):
        for widget in self.classes_list.winfo_children():
            widget.destroy()
        
        classes = get_all_classes()
        for cls in classes:
            btn = ctk.CTkButton(self.classes_list, text=f"{cls['name']} - {cls['section']}", 
                                command=lambda c=cls: self.select_class(c))
            btn.pack(fill="x", pady=5)
            
    def select_class(self, cls):
        self.selected_class_id = cls['id']
        self.load_subjects()
        
    def load_subjects(self):
        for widget in self.subjects_list.winfo_children():
            widget.destroy()
            
        subjects = get_subjects_by_class(self.selected_class_id)
        for sub in subjects:
            ctk.CTkLabel(self.subjects_list, text=sub['name']).pack(anchor="w", pady=5)
            
    def add_class_dialog(self):
        fields = [
            {'key': 'name', 'label': 'Class Name', 'type': 'entry', 'required': True},
            {'key': 'section', 'label': 'Section', 'type': 'entry', 'required': True}
        ]
        FormDialog(self, "Add Class", fields, self.save_class)
        
    def save_class(self, data):
        add_class(data['name'], data['section'])
        self.load_classes()
