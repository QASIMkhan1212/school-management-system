from utils.pdf_generator import generate_result_card
from utils.excel_exporter import export_students
from database.db import add_class, add_student, add_exam, save_marks, add_subject, initialize_database
import os

# Initialize DB
initialize_database()

# Ensure report dir exists
os.makedirs("reports", exist_ok=True)

# Seed Data
class_id = add_class("Grade 1", "A")
subject_id = add_subject("Mathematics", "MATH101", class_id)
student_id = add_student("Test Student", "001", class_id, "2015-01-01", "Male", "Address", "Parent", "123", "123", "test@test.com", None)
exam_id = add_exam("Mid Term", class_id, "2024-06-01", 100)
save_marks(student_id, exam_id, subject_id, 85, 100)

# Test PDF
try:
    pdf_path = generate_result_card(student_id, exam_id, "reports/result_card_test.pdf")
    print(f"PDF Path: {os.path.abspath(pdf_path)}")
except Exception as e:
    print(f"PDF error: {e}")
    import traceback
    traceback.print_exc()

# Test Excel
try:
    xlsx_path = export_students(None, "reports/students_test.xlsx")
    print(f"Excel Path: {os.path.abspath(xlsx_path)}")
except Exception as e:
    print(f"Excel error: {e}")
