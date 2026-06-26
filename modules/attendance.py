import customtkinter as ctk
from database.db import get_all_classes, get_class_attendance, bulk_mark_attendance
from utils.helpers import today_str
from components.confirm_dialog import ConfirmDialog

from utils.theme import COLORS

class AttendanceFrame(ctk.CTkFrame):
    def __init__(self, parent, user_data):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        self.user_data = user_data
        
        # UI Setup - Simplified for brevity as it needs tabs
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.tab_mark = self.tabview.add("Mark Attendance")
        
        # Mark Attendance Tab
        self.setup_mark_tab()
        
    def setup_mark_tab(self):
        # Class Selection
        ctk.CTkLabel(self.tab_mark, text="Class:").pack()
        self.class_combo = ctk.CTkComboBox(self.tab_mark, values=[f"{c['name']} - {c['section']}" for c in get_all_classes()])
        self.class_combo.pack()
        
        # Date Selection
        ctk.CTkLabel(self.tab_mark, text="Date:").pack()
        self.date_entry = ctk.CTkEntry(self.tab_mark)
        self.date_entry.insert(0, today_str())
        self.date_entry.pack()
        
        ctk.CTkButton(self.tab_mark, text="Load", command=self.load_attendance).pack()
        
        # Attendance List container
        self.attendance_container = ctk.CTkScrollableFrame(self.tab_mark)
        self.attendance_container.pack(fill="both", expand=True)
        
        ctk.CTkButton(self.tab_mark, text="Save Attendance", command=self.save_attendance).pack()
        
        self.student_rows = {}
        
    def load_attendance(self):
        # Clear existing
        for widget in self.attendance_container.winfo_children():
            widget.destroy()
        self.student_rows = {}
        
        # Get selected class
        class_str = self.class_combo.get()
        if not class_str: return
        class_id = [c['id'] for c in get_all_classes() if f"{c['name']} - {c['section']}" == class_str][0]
        date = self.date_entry.get()
        
        students = get_class_attendance(class_id, date)
        
        for s in students:
            row = ctk.CTkFrame(self.attendance_container)
            row.pack(fill="x", pady=2)
            ctk.CTkLabel(row, text=s['name']).pack(side="left", padx=5)
            
            # Status Segmented Button
            seg = ctk.CTkSegmentedButton(row, values=["present", "absent", "leave"])
            seg.set(s['status'] or "present")
            seg.pack(side="right", padx=5)
            self.student_rows[s['id']] = seg

    def save_attendance(self):
        date = self.date_entry.get()
        attendance_dict = {s_id: seg.get() for s_id, seg in self.student_rows.items()}
        
        # Get selected class
        class_str = self.class_combo.get()
        class_id = [c['id'] for c in get_all_classes() if f"{c['name']} - {c['section']}" == class_str][0]
        
        bulk_mark_attendance(class_id, date, attendance_dict, marked_by=self.user_data['id'])
        
        from utils.helpers import show_toast
        show_toast(self.winfo_toplevel(), "Attendance saved successfully!", "success")
