import openpyxl
from database.db import get_all_students

def export_students(class_id: int | None, output_path: str) -> str:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Students"
    
    headers = ["Name", "Roll No", "Gender"]
    ws.append(headers)
    
    students = get_all_students()
    for s in students:
        ws.append([s['name'], s['roll_no'], s['gender']])
        
    wb.save(output_path)
    return output_path

def export_attendance(class_id: int, month_year: str, output_path: str) -> str:
    # Minimal implementation for testing
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["Date", "Status"])
    wb.save(output_path)
    return output_path
