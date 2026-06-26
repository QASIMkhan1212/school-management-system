import customtkinter as ctk
from utils.pdf_generator import generate_result_card
from utils.excel_exporter import export_students
import os

class ReportsFrame(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        ctk.CTkLabel(self, text="Reports & Exports", font=("Segoe UI", 20, "bold")).pack(pady=20)
        
        # Simple test button for PDF
        ctk.CTkButton(self, text="Generate Test Result Card (PDF)", command=self.test_pdf).pack(pady=10)
        # Simple test button for Excel
        ctk.CTkButton(self, text="Generate Test Student List (Excel)", command=self.test_excel).pack(pady=10)

    def test_pdf(self):
        output = "reports/test_result.pdf"
        # Using hardcoded IDs for test (should really get these from DB)
        generate_result_card(1, 1, output)
        print(f"PDF generated: {os.path.abspath(output)}")

    def test_excel(self):
        output = "reports/test_students.xlsx"
        export_students(None, output)
        print(f"Excel generated: {os.path.abspath(output)}")
