import re
from datetime import datetime

def validate_required(value: str, field_name: str) -> tuple[bool, str]:
    if not value or len(value.strip()) == 0:
        return False, f"{field_name} is required."
    return True, ""

def validate_phone(phone: str) -> tuple[bool, str]:
    if not phone or not re.match(r'^[0-9+ -]{10,13}$', phone):
        return False, "Phone number must be 10-13 digits."
    return True, ""

def validate_email(email: str) -> tuple[bool, str]:
    if email and not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return False, "Invalid email format."
    return True, ""

def validate_date(date_str: str) -> tuple[bool, str]:
    try:
        if date_str:
            datetime.strptime(date_str, '%Y-%m-%d')
        return True, ""
    except ValueError:
        return False, "Invalid date format."

def validate_marks(marks: str, max_marks: float) -> tuple[bool, str]:
    try:
        val = float(marks)
        if val < 0 or val > max_marks:
            return False, f"Marks must be between 0 and {max_marks}."
        return True, ""
    except ValueError:
        return False, "Marks must be a number."

def validate_positive_number(value: str, field_name: str) -> tuple[bool, str]:
    try:
        if float(value) <= 0:
            return False, f"{field_name} must be positive."
        return True, ""
    except ValueError:
        return False, f"{field_name} must be a number."

def validate_roll_no(roll_no: str) -> tuple[bool, str]:
    if not roll_no or not re.match(r'^[a-zA-Z0-9-]+$', roll_no):
        return False, "Roll number must be alphanumeric."
    return True, ""
