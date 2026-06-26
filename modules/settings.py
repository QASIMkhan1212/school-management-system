import customtkinter as ctk
from utils.theme import COLORS, FONTS, LAYOUT
from database.db import get_all_settings, set_setting
from utils.helpers import show_toast

class SettingsFrame(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.parent = parent
        
        self.tabview = ctk.CTkTabview(self, segmented_button_selected_color=COLORS["accent_blue"])
        self.tabview.pack(fill="both", expand=True, padx=LAYOUT["card_padding"], pady=LAYOUT["card_padding"])
        
        self.tabview.add("School Info")
        self.tabview.add("User Management")
        self.tabview.add("Change Password")
        self.tabview.add("Backup & Restore")
        
        self._setup_school_info_tab()
        # Other tabs placeholder for now
        
    def _setup_school_info_tab(self):
        tab = self.tabview.tab("School Info")
        settings = get_all_settings()
        
        # School Info
        fields = [("School Name", "school_name"), ("School Address", "school_address"), 
                  ("Phone", "school_phone"), ("Email", "school_email"),
                  ("Current Session", "current_session"), ("Currency Symbol", "currency_symbol")]
        
        self.entries = {}
        for label, key in fields:
            ctk.CTkLabel(tab, text=f"{label}:", font=FONTS["body_lg"]).pack(anchor="w", pady=5)
            entry = ctk.CTkEntry(tab, width=400)
            entry.insert(0, settings.get(key, ""))
            entry.pack(anchor="w", pady=5)
            self.entries[key] = entry
        
        ctk.CTkButton(tab, text="Save Settings", command=self._save_settings, fg_color=COLORS["accent_blue"]).pack(pady=20)
        
    def _save_settings(self):
        for key, entry in self.entries.items():
            set_setting(key, entry.get())
        show_toast(self.parent, "Settings saved successfully!")

    def _setup_user_mgmt_tab(self):
        tab = self.tabview.tab("User Management")
        ctk.CTkLabel(tab, text="User Management functionality would go here.", font=FONTS["body_md"]).pack(pady=20)

    def _setup_password_tab(self):
        tab = self.tabview.tab("Change Password")
        ctk.CTkLabel(tab, text="Change Password functionality would go here.", font=FONTS["body_md"]).pack(pady=20)

    def _setup_backup_tab(self):
        tab = self.tabview.tab("Backup & Restore")
        ctk.CTkButton(tab, text="Create Backup Now", fg_color=COLORS["accent_purple"]).pack(pady=10)
        ctk.CTkButton(tab, text="Restore from Backup", fg_color=COLORS["accent_red"]).pack(pady=10)

    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.parent = parent
        
        self.tabview = ctk.CTkTabview(self, segmented_button_selected_color=COLORS["accent_blue"])
        self.tabview.pack(fill="both", expand=True, padx=LAYOUT["card_padding"], pady=LAYOUT["card_padding"])
        
        self.tabview.add("School Info")
        self.tabview.add("User Management")
        self.tabview.add("Change Password")
        self.tabview.add("Backup & Restore")
        
        self._setup_school_info_tab()
        self._setup_user_mgmt_tab()
        self._setup_password_tab()
        self._setup_backup_tab()
