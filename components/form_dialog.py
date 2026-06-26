import customtkinter as ctk
from utils.theme import COLORS, FONTS, LAYOUT

class FormDialog(ctk.CTkToplevel):
    def __init__(self, parent, title: str, fields: list[dict], on_save: callable, initial_data: dict = None):
        super().__init__(parent)
        self.title(title)
        self.geometry("600x700")
        self.grab_set()
        
        self.fields = fields
        self.on_save = on_save
        self.initial_data = initial_data or {}
        self.entries = {}
        self.error_labels = {}
        self.combobox_maps = {}  # Map label to value

        self.setup_ui()
        
        self.bind("<Escape>", lambda e: self.destroy())
        
        self.lift()
        self.focus_force()

    def setup_ui(self):
        self.grid_columnconfigure(0, weight=1)
        
        # Main container with a subtle background
        container = ctk.CTkFrame(self, fg_color=COLORS["bg_secondary"], corner_radius=LAYOUT["corner_radius"])
        container.pack(fill="both", expand=True, padx=30, pady=30)
        
        # Scrollable area inside the container
        scrollable = ctk.CTkScrollableFrame(container, fg_color="transparent")
        scrollable.pack(fill="both", expand=True, padx=15, pady=15)
        
        for field in self.fields:
            key = field['key']
            ctk.CTkLabel(scrollable, text=field['label'], font=FONTS["heading_sm"], text_color=COLORS["text_secondary"]).pack(anchor="w", pady=(10, 0))
            
            if field['type'] == 'entry':
                entry = ctk.CTkEntry(scrollable, height=LAYOUT["input_height"], fg_color=COLORS["bg_input"])
                if key in self.initial_data:
                    entry.insert(0, str(self.initial_data[key]))
                entry.pack(fill="x", pady=5)
                self.entries[key] = entry
            
            elif field['type'] == 'combobox':
                options = field.get('options', [])
                labels = [o['label'] for o in options]
                self.combobox_maps[key] = {o['label']: o['value'] for o in options}
                
                combo = ctk.CTkComboBox(scrollable, values=labels, height=LAYOUT["input_height"], state="readonly", fg_color=COLORS["bg_input"])
                combo.set(labels[0] if labels else "")
                combo.pack(fill="x", pady=5)
                self.entries[key] = combo

            err = ctk.CTkLabel(scrollable, text="", text_color=COLORS["accent_red"], font=FONTS["body_sm"])
            err.pack(anchor="w")
            self.error_labels[key] = err

        btn_save = ctk.CTkButton(container, text="Save", command=self.validate_and_save, fg_color=COLORS["accent_blue"], height=LAYOUT["button_height"])
        btn_save.pack(pady=20)

    def validate_and_save(self):
        data = {}
        valid = True
        for field in self.fields:
            key = field['key']
            val = self.entries[key].get()
            
            if field.get('required') and not val:
                self.error_labels[key].configure(text="Required field")
                valid = False
            else:
                self.error_labels[key].configure(text="")
                # Map value if it's a combobox
                if field['type'] == 'combobox':
                    data[key] = self.combobox_maps[key].get(val)
                    print(f"DEBUG: Combobox {key} val: '{val}', map: {self.combobox_maps[key]}, result: {data[key]}")
                else:
                    data[key] = val
        
        if valid:
            self.on_save(data)
            self.destroy()
