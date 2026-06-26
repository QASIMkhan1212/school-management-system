
import customtkinter as ctk
from utils.theme import COLORS, FONTS, LAYOUT

class DataTable(ctk.CTkScrollableFrame):
    def __init__(self, parent, columns: list[dict], data: list[dict],
                 on_view=None, on_edit=None, on_delete=None, **kwargs):
        super().__init__(parent, fg_color=COLORS["bg_primary"], **kwargs)
        
        self.columns = columns
        self.data = data
        self.on_view = on_view
        self.on_edit = on_edit
        self.on_delete = on_delete

        self._render_header()
        self.update_data(data)

    def _render_header(self):
        header_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_secondary"], height=LAYOUT["table_row_height"])
        header_frame.pack(fill="x", pady=(0, 10))
        
        for i, col in enumerate(self.columns):
            ctk.CTkLabel(header_frame, text=col["label"], font=FONTS["heading_md"], text_color=COLORS["accent_blue"]).grid(row=0, column=i, padx=20, sticky="w")

    def update_data(self, data: list[dict]):
        # Clear existing rows (keep header)
        for child in self.winfo_children()[1:]:
            child.destroy()
            
        for i, row_data in enumerate(data):
            # Alternating row colors
            row_bg = COLORS["bg_card"] if i % 2 == 0 else COLORS["bg_primary"]
            row_frame = ctk.CTkFrame(self, fg_color=row_bg, height=LAYOUT["table_row_height"], corner_radius=LAYOUT["corner_radius"])
            row_frame.pack(fill="x", pady=5, padx=5)
            
            for j, col in enumerate(self.columns):
                ctk.CTkLabel(row_frame, text=str(row_data.get(col["key"], "")), font=FONTS["body_lg"], text_color=COLORS["text_primary"]).grid(row=0, column=j, padx=20, pady=10, sticky="w")
            
            # Action buttons
            action_frame = ctk.CTkFrame(row_frame, fg_color="transparent")
            action_frame.grid(row=0, column=len(self.columns), padx=20, sticky="e")
            
            btn_style = {"width": 70, "height": 30, "font": FONTS["body_md"]}
            if self.on_view:
                ctk.CTkButton(action_frame, text="View", fg_color=COLORS["accent_blue"], command=lambda r=row_data: self.on_view(r), **btn_style).pack(side="left", padx=5)
            if self.on_edit:
                ctk.CTkButton(action_frame, text="Edit", fg_color=COLORS["accent_green"], command=lambda r=row_data: self.on_edit(r), **btn_style).pack(side="left", padx=5)
            if self.on_delete:
                ctk.CTkButton(action_frame, text="Delete", fg_color=COLORS["accent_red"], command=lambda r=row_data: self.on_delete(r), **btn_style).pack(side="left", padx=5)
