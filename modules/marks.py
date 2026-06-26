import customtkinter as ctk
from utils.theme import COLORS

class MarksFrame(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        label = ctk.CTkLabel(self, text="Marks Management (Coming Soon)", text_color=COLORS["text_primary"])
        label.pack(expand=True)
