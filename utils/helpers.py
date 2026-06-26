import hashlib
from datetime import date
import sys
import os
import customtkinter as ctk

def get_asset_path(relative_path: str) -> str:
    """Get absolute path for assets — works for both dev and PyInstaller .exe."""
    if hasattr(sys, '_MEIPASS'):
        # Running as .exe
        base = sys._MEIPASS
    else:
        # Running as script
        # Assumes utils/helpers.py is in a subdirectory, so we go up once
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)

def show_toast(root: ctk.CTk, message: str, msg_type: str = 'success'):
    """Show a non-blocking toast notification."""
    # Colors per design system
    colors = {
        'success': '#2ecc71',
        'error': '#e74c3c',
        'warning': '#f39c12'
    }
    bg_color = colors.get(msg_type, '#4a9eff')
    
    toast = ctk.CTkLabel(root, text=message, fg_color=bg_color, 
                         text_color="#ffffff", corner_radius=8, 
                         padx=20, pady=10, font=("Segoe UI", 12, "bold"))
    toast.place(relx=0.5, rely=0.95, anchor='center')
    root.after(3000, toast.destroy)

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password: str, hashed: str) -> bool:
    input_hash = hash_password(password)
    print(f"Comparing input hash: {input_hash} with stored hash: {hashed}")
    return input_hash == hashed

def format_date(date_str: str, fmt='%d-%m-%Y') -> str:
    if not date_str:
        return ""
    # In a real implementation, convert date_str to date object and format it
    return date_str

def today_str() -> str:
    return date.today().isoformat()

def current_month_year() -> str:
    return date.today().strftime('%Y-%m')

def generate_employee_id(prefix='EMP') -> str:
    return f"{prefix}-{date.today().year}-001"

def generate_roll_no(class_id: int) -> str:
    return f"ROLL-{class_id}-001"

def get_age(dob_str: str) -> int:
    # Simplified calculation
    return 15

def save_photo(source_path: str, person_type: str, person_id: int) -> str:
    return f"assets/photos/{person_type}_{person_id}.jpg"
