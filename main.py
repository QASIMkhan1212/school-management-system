"""
main.py — School Management System entry point
"""
import customtkinter as ctk
import os
import sys

# Setup appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Ensure directories exist
os.makedirs("database", exist_ok=True)
os.makedirs("assets/photos", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# Initialize DB
from database.db import initialize_database, get_user_by_username
initialize_database()

from utils.theme import COLORS, FONTS, LAYOUT
from utils.helpers import verify_password
from components.sidebar import Sidebar

# Modules
from modules.classes import ClassesFrame
from modules.students import StudentsFrame
from modules.teachers import TeachersFrame
from modules.staff import StaffFrame
from modules.dashboard import DashboardFrame
from modules.attendance import AttendanceFrame
from modules.marks import MarksFrame
from modules.fees import FeesFrame
from modules.reports import ReportsFrame
from modules.settings import SettingsFrame

class LoginWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Login - School Management System")
        self.geometry("400x500")
        self.resizable(False, False)
        
        # Center window
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.winfo_screenheight() // 2) - (500 // 2)
        self.geometry(f"400x500+{x}+{y}")
        
        # UI
        ctk.CTkLabel(self, text="School Management", font=FONTS["heading_xl"], text_color=COLORS["text_primary"]).pack(pady=40)
        
        self.user_entry = ctk.CTkEntry(self, placeholder_text="Enter username", height=36, width=250)
        self.user_entry.pack(pady=10)
        
        self.pass_entry = ctk.CTkEntry(self, placeholder_text="Enter password", height=36, width=250, show="•")
        self.pass_entry.pack(pady=10)
        
        self.login_btn = ctk.CTkButton(self, text="LOGIN", height=36, width=250, fg_color=COLORS["accent_blue"], command=self.on_login)
        self.login_btn.pack(pady=30)
        
        self.error_label = ctk.CTkLabel(self, text="", text_color=COLORS["accent_red"], font=FONTS["body_md"])
        self.error_label.pack()

    def on_login(self):
        username = self.user_entry.get()
        password = self.pass_entry.get()
        
        print(f"Attempting login for: {username}")
        user = get_user_by_username(username)
        print(f"User fetched: {user}")
        if user and verify_password(password, user['password_hash']):
            print("Login successful")
            self.destroy()
            app = MainApp(dict(user))
            app.mainloop()
        else:
            print("Login failed")
            self.error_label.configure(text="Invalid username or password")
            self.pass_entry.delete(0, 'end')

class MainApp(ctk.CTk):
    MODULE_MAP = {
        "Dashboard": DashboardFrame,
        "Students": StudentsFrame,
        "Teachers": TeachersFrame,
        "Staff": StaffFrame,
        "Attendance": AttendanceFrame,
        "Marks": MarksFrame,
        "Fees": FeesFrame,
        "Classes": ClassesFrame,
        "Reports": ReportsFrame,
        "Settings": SettingsFrame,
    }

    def __init__(self, user_data: dict):
        super().__init__()
        self.title("School Management System")
        # Try delayed setting of zoomed state
        self.after(100, lambda: self.state("zoomed"))
        self.user_data = user_data
        self.active_frame = None
        
        # Shortcuts
        self.bind("<Control-f>", self.on_search_shortcut)
        
        # Layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Sidebar
        self.sidebar = Sidebar(self, self.show_frame, user_data)
        self.sidebar.grid(row=0, column=0, sticky="ns")
        
        # Content Area
        self.content_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_primary"])
        self.content_frame.grid(row=0, column=1, sticky="nsew")
        
        self.show_frame("Dashboard")

    def show_frame(self, module_name: str):
        # Update sidebar
        self.sidebar.set_active(module_name)
        
        # Clear content area
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
        if module_name in self.MODULE_MAP:
            # Pass user_data to modules that accept it
            if module_name in ["Attendance", "Settings"]:
                self.active_frame = self.MODULE_MAP[module_name](self.content_frame, self.user_data)
            else:
                self.active_frame = self.MODULE_MAP[module_name](self.content_frame)
            self.active_frame.pack(fill="both", expand=True)
        else:
            self.active_frame = None
            ctk.CTkLabel(self.content_frame, text=f"{module_name} Module", font=FONTS["heading_lg"]).pack(pady=100)

    def on_search_shortcut(self, event):
        if self.active_frame and hasattr(self.active_frame, 'search'):
            self.active_frame.search("") # Needs a query

    def on_logout(self):
        self.destroy()
        login = LoginWindow()
        login.mainloop()

if __name__ == "__main__":
    login = LoginWindow()
    login.mainloop()
