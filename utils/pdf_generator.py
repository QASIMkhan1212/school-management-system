from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from database.db import get_student_by_id, get_student_marks, get_student_result_summary, get_class_by_id, get_all_subjects
import os

def generate_result_card(student_id: int, exam_id: int, output_path: str) -> str:
    student = get_student_by_id(student_id)
    if not student:
        print(f"Error: Student {student_id} not found")
        return ""
        
    marks = get_student_marks(student_id, exam_id)
    summary = get_student_result_summary(student_id, exam_id)
    class_info = get_class_by_id(student['class_id'])
    
    if not class_info:
        print(f"Warning: Class {student['class_id']} not found for student {student_id}")
        class_info = {'name': 'N/A', 'section': 'N/A'}

    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter
    
    c.setFont("Helvetica-Bold", 20)
    c.drawString(100, height - 50, "Result Card")
    
    c.setFont("Helvetica", 12)
    c.drawString(100, height - 80, f"Student: {student['name']}")
    c.drawString(100, height - 100, f"Roll No: {student['roll_no']}")
    c.drawString(100, height - 120, f"Class: {class_info['name']} - {class_info['section']}")
    
    y = height - 160
    c.drawString(100, y, "Subject | Marks Obtained | Max Marks")
    y -= 20
    
    subjects = {s['id']: s['name'] for s in get_all_subjects()}
    
    for mark in marks:
        c.drawString(100, y, f"{subjects[mark['subject_id']]} | {mark['marks']} | {mark['max_marks']}")
        y -= 20
        
    c.setFont("Helvetica-Bold", 12)
    c.drawString(100, y - 20, f"Total Marks: {summary['total_marks']} / {summary['total_max']}")
    c.drawString(100, y - 40, f"Percentage: {summary['percentage']}% | Grade: {summary['grade']}")
    
    c.save()
    return output_path

def generate_fee_receipt(payment_id: int, output_path: str) -> str:
    # Minimal implementation for testing
    c = canvas.Canvas(output_path, pagesize=letter)
    c.drawString(100, 700, f"Fee Receipt #{payment_id}")
    c.save()
    return output_path

def generate_attendance_report(class_id: int, start_date: str,
                                end_date: str, output_path: str) -> str:
    # Minimal implementation for testing
    c = canvas.Canvas(output_path, pagesize=letter)
    c.drawString(100, 700, f"Attendance Report for Class {class_id}")
    c.save()
    return output_path
