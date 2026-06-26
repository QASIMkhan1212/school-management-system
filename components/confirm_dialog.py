
import customtkinter as ctk
from utils.theme import COLORS, FONTS, LAYOUT

class ConfirmDialog(ctk.CTkToplevel):
    def __init__(self, parent, title: str, message: str,
                 on_confirm: callable, on_cancel: callable = None):
        super().__init__(parent)
        
        self.title(title)
        self.geometry("300x150")
        self.resizable(False, False)
        self.attributes("-topmost", True)
        self.grab_set()  # Make modal
        self.bind("<Escape>", lambda e: self.destroy())

        self.on_confirm = on_confirm
        self.on_cancel = on_cancel

        # Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self, text=message, font=FONTS["body_lg"], text_color=COLORS["text_primary"]).grid(row=0, column=0, padx=20, pady=20)

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.grid(row=1, column=0, padx=20, pady=10)

        ctk.CTkButton(btn_frame, text="Confirm", fg_color=COLORS["accent_red"], 
                      command=self._confirm).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="Cancel", fg_color=COLORS["text_muted"], 
                      command=self._cancel).pack(side="left", padx=5)

    def _confirm(self):
        if self.on_confirm:
            self.on_confirm()
        self.destroy()

    def _cancel(self):
        if self.on_cancel:
            self.on_cancel()
        self.destroy()
