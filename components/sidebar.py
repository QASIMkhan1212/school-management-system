import customtkinter as ctk
from utils.theme import COLORS, FONTS, LAYOUT
from database.db import get_setting

class Sidebar(ctk.CTkFrame):
    def __init__(self, parent, nav_callback, user_data):
        super().__init__(parent, width=LAYOUT["sidebar_width"], fg_color=COLORS["bg_secondary"], corner_radius=0)
        self.nav_callback = nav_callback
        self.user_data = user_data
        
        # Logo/Header
        school_name = get_setting("school_name") or "SMS"
        ctk.CTkLabel(self, text=school_name, font=FONTS["heading_md"], text_color=COLORS["accent_blue"], wraplength=200).pack(pady=20)
        
        # Nav items
        self.nav_items = [
            ("Dashboard", "dashboard.png"),
            ("Students", "students.png"),
            ("Teachers", "teachers.png"),
            ("Staff", "staff.png"),
            ("Attendance", "attendance.png"),
            ("Marks", "marks.png"),
            ("Fees", "fees.png"),
            ("Classes", "classes.png"),
            ("Reports", "reports.png"),
            ("Settings", "settings.png"),
        ]
        
        self.buttons = {}
        for label, icon in self.nav_items:
            # Teacher restrictions
            if user_data['role'] == 'teacher' and label in ['Settings', 'Classes']:
                continue
                
            btn = ctk.CTkButton(self, text=label, font=FONTS["nav"], 
                                fg_color="transparent", text_color=COLORS["text_primary"],
                                height=LAYOUT["button_height"], corner_radius=LAYOUT["corner_radius"],
                                anchor="w", command=lambda l=label: self.nav_callback(l))
            btn.pack(fill="x", padx=LAYOUT["widget_gap"], pady=LAYOUT["widget_gap"]//2)
            self.buttons[label] = btn
            
        # Logout
        ctk.CTkButton(self, text="Logout", font=FONTS["nav"], fg_color=COLORS["accent_red"],
                      height=LAYOUT["button_height"], corner_radius=LAYOUT["corner_radius"],
                      command=parent.on_logout).pack(side="bottom", fill="x", padx=LAYOUT["widget_gap"], pady=LAYOUT["card_padding"])

    def set_active(self, module_name: str):
        for label, btn in self.buttons.items():
            if label == module_name:
                btn.configure(fg_color=COLORS["accent_green"])
            else:
                btn.configure(fg_color="transparent")
