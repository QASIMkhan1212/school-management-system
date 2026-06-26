# School Management System — Complete Architecture & Build Guide

> **Purpose of this document:** This is the single source of truth for building the
> School Management System from scratch. Follow every section in order. Do not skip
> steps or make assumptions. Every module, schema, function, and UI component is
> specified here.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Tech Stack](#2-tech-stack)
3. [Project File Structure](#3-project-file-structure)
4. [Design System](#4-design-system)
5. [Database Schema](#5-database-schema)
6. [Module Specifications](#6-module-specifications)
   - 6.1 Database Layer (`db.py`)
   - 6.2 Utilities
   - 6.3 Login Window
   - 6.4 Main Application Window
   - 6.5 Dashboard
   - 6.6 Student Management
   - 6.7 Teacher Management
   - 6.8 Staff Management
   - 6.9 Class & Subject Management
   - 6.10 Attendance Management
   - 6.11 Marks & Results
   - 6.12 Fee Management
   - 6.13 Reports
   - 6.14 Settings
7. [Reusable Components](#7-reusable-components)
8. [Build Order](#8-build-order)
9. [requirements.txt](#9-requirementstxt)
10. [Entry Point — main.py](#10-entry-point--mainpy)
11. [Packaging with PyInstaller](#11-packaging-with-pyinstaller)
12. [Validation Rules](#12-validation-rules)
13. [Error Handling Guidelines](#13-error-handling-guidelines)
14. [Edge Cases & Notes](#14-edge-cases--notes)

---

## 1. Project Overview

**Name:** School Management System (SMS)
**Platform:** Windows Desktop (also runs on macOS/Linux without modification)
**Language:** Python 3.10+
**GUI Framework:** customtkinter
**Database:** SQLite3 (single `.db` file, no server required)
**Distribution:** Packaged as a standalone `.exe` via PyInstaller

### What the System Does

- Stores and manages **Students**, **Teachers**, and **Staff** profiles
- Tracks **Attendance** for students and staff daily
- Records **Exam Marks** and generates **Result Cards**
- Manages **Fee collection**, pending dues, and receipt generation
- Organizes **Classes, Sections, and Subjects**
- Generates **PDF Reports** for results, fees, and attendance
- Exports data to **Excel (.xlsx)**
- Provides a **Dashboard** with summary stats and charts
- Has a **Login system** with Admin and Teacher roles

### Key Design Decisions

- **No internet required** — fully offline, SQLite file lives in the same folder as the app
- **Single `.exe` output** — users double-click it, no Python installation needed
- **Dark theme by default** — using customtkinter's built-in dark mode
- **One window at a time** — sidebar navigation replaces the active frame, does not open new windows (except dialogs)
- **All dialogs are `CTkToplevel`** — not `tk.Toplevel`

---

## 2. Tech Stack

| Component        | Library/Tool          | Version   | Purpose                          |
|------------------|-----------------------|-----------|----------------------------------|
| GUI              | customtkinter         | >=5.2.0   | Modern themed Tkinter widgets    |
| Database         | sqlite3               | built-in  | Local data persistence           |
| Charts           | matplotlib            | >=3.7.0   | Dashboard graphs                 |
| PDF Generation   | reportlab             | >=4.0.0   | Report cards, fee receipts       |
| Excel Export     | openpyxl              | >=3.1.0   | Export tables to .xlsx           |
| Image Handling   | Pillow                | >=10.0.0  | Student/staff photos             |
| Date Handling    | tkcalendar            | >=1.6.1   | Date picker widget               |
| Password Hashing | hashlib               | built-in  | SHA-256 for login passwords      |
| Packaging        | PyInstaller           | >=6.0.0   | Build standalone .exe            |

Install all with:
```
pip install customtkinter matplotlib reportlab openpyxl Pillow tkcalendar pyinstaller
```

---

## 3. Project File Structure

Create **exactly** this structure. Every file listed must be created.

```
school_management/
│
├── main.py                          # Entry point — runs login, then main app
├── requirements.txt
├── README.md
│
├── database/
│   ├── __init__.py                  # Empty file
│   ├── db.py                        # Connection, init, all CRUD functions
│   └── school.db                    # Auto-created on first run (do not create manually)
│
├── modules/
│   ├── __init__.py                  # Empty file
│   ├── dashboard.py                 # Dashboard frame
│   ├── students.py                  # Student management frame
│   ├── teachers.py                  # Teacher management frame
│   ├── staff.py                     # Non-teaching staff frame
│   ├── attendance.py                # Attendance frame
│   ├── marks.py                     # Marks & results frame
│   ├── fees.py                      # Fee management frame
│   ├── classes.py                   # Class & subject management frame
│   ├── reports.py                   # Reports & export frame
│   └── settings.py                  # Settings frame
│
├── utils/
│   ├── __init__.py                  # Empty file
│   ├── pdf_generator.py             # All PDF generation functions
│   ├── excel_exporter.py            # All Excel export functions
│   ├── validators.py                # Input validation functions
│   └── helpers.py                   # Shared utility functions
│
├── components/
│   ├── __init__.py                  # Empty file
│   ├── sidebar.py                   # Left navigation sidebar
│   ├── data_table.py                # Reusable CTkScrollableFrame table
│   ├── form_dialog.py               # Reusable add/edit dialog base class
│   └── confirm_dialog.py            # Yes/No confirmation dialog
│
└── assets/
    ├── logo.png                     # App logo (256x256 PNG, create a placeholder)
    ├── logo.ico                     # App icon for PyInstaller (convert from logo.png)
    └── icons/                       # Optional: 24x24 sidebar icons (PNG)
        ├── dashboard.png
        ├── students.png
        ├── teachers.png
        ├── staff.png
        ├── attendance.png
        ├── marks.png
        ├── fees.png
        ├── classes.png
        ├── reports.png
        └── settings.png
```

> **Note on `__init__.py` files:** Every folder inside `school_management/` that contains
> Python files must have an empty `__init__.py`. This ensures Python treats them as packages
> and imports work correctly after PyInstaller packaging.

> **Note on assets:** If real icons/logo are not available, the app must still run. Wrap
> all asset loading in try/except and fall back to no icon gracefully.

---

## 4. Design System

All UI must follow this design system consistently.

### 4.1 Theme

```python
# Set at the very top of main.py before any window is created
import customtkinter as ctk
ctk.set_appearance_mode("dark")       # Options: "dark", "light", "system"
ctk.set_default_color_theme("blue")   # Options: "blue", "green", "dark-blue"
```

### 4.2 Color Palette

Use these exact hex codes for all custom coloring:

```python
COLORS = {
    # Backgrounds
    "bg_primary":    "#1a1a2e",   # Main window background (very dark navy)
    "bg_secondary":  "#16213e",   # Sidebar background
    "bg_card":       "#0f3460",   # Card / panel background
    "bg_input":      "#1e1e3a",   # Input field background

    # Accents
    "accent_blue":   "#4a9eff",   # Primary action buttons, highlights
    "accent_green":  "#2ecc71",   # Success states, active nav items
    "accent_red":    "#e74c3c",   # Delete, danger actions
    "accent_orange": "#f39c12",   # Warnings, pending status
    "accent_purple": "#9b59b6",   # Secondary accent

    # Text
    "text_primary":  "#ffffff",   # Main text
    "text_secondary":"#a0aec0",   # Subtext, labels
    "text_muted":    "#718096",   # Placeholder, disabled

    # Status colors (for badges/tags)
    "status_present":"#2ecc71",
    "status_absent": "#e74c3c",
    "status_leave":  "#f39c12",
    "status_paid":   "#2ecc71",
    "status_pending":"#e74c3c",
    "status_partial":"#f39c12",
}
```

### 4.3 Typography

```python
FONTS = {
    "heading_xl":  ("Segoe UI", 28, "bold"),   # Window title
    "heading_lg":  ("Segoe UI", 20, "bold"),   # Section headers
    "heading_md":  ("Segoe UI", 16, "bold"),   # Card titles
    "heading_sm":  ("Segoe UI", 14, "bold"),   # Sub-section headers
    "body_lg":     ("Segoe UI", 13),           # Normal body text
    "body_md":     ("Segoe UI", 12),           # Table cells, labels
    "body_sm":     ("Segoe UI", 11),           # Secondary text
    "mono":        ("Consolas", 11),           # IDs, codes
    "nav":         ("Segoe UI", 13, "bold"),   # Sidebar nav items
}
```

### 4.4 Spacing & Sizing

```python
LAYOUT = {
    "sidebar_width":    220,   # Fixed sidebar width in pixels
    "topbar_height":    60,    # Top bar height
    "card_padding":     20,    # Inner padding for cards
    "section_gap":      16,    # Gap between sections
    "widget_gap":       10,    # Gap between form fields
    "button_height":    36,    # Standard button height
    "input_height":     36,    # Standard input height
    "table_row_height": 40,    # Table row height
    "corner_radius":    8,     # Button/frame corner radius
    "border_width":     1,     # Card border width
}
```

### 4.5 Standard Widget Configurations

Always use these configs for consistency:

```python
# Standard CTkEntry
entry = ctk.CTkEntry(
    parent,
    height=36,
    corner_radius=8,
    border_color="#4a9eff",
    fg_color="#1e1e3a",
    text_color="#ffffff",
    placeholder_text_color="#718096",
    font=("Segoe UI", 12)
)

# Standard CTkButton (primary)
btn_primary = ctk.CTkButton(
    parent,
    height=36,
    corner_radius=8,
    fg_color="#4a9eff",
    hover_color="#2980b9",
    text_color="#ffffff",
    font=("Segoe UI", 13, "bold")
)

# Standard CTkButton (danger)
btn_danger = ctk.CTkButton(
    parent,
    height=36,
    corner_radius=8,
    fg_color="#e74c3c",
    hover_color="#c0392b",
    text_color="#ffffff",
    font=("Segoe UI", 13, "bold")
)

# Standard CTkButton (secondary/outline)
btn_secondary = ctk.CTkButton(
    parent,
    height=36,
    corner_radius=8,
    fg_color="transparent",
    border_color="#4a9eff",
    border_width=1,
    text_color="#4a9eff",
    hover_color="#1e1e3a",
    font=("Segoe UI", 13)
)
```

---

## 5. Database Schema

### 5.1 Connection Setup (in `database/db.py`)

```python
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "school.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row   # Enables dict-like row access: row["name"]
    conn.execute("PRAGMA foreign_keys = ON")  # Enforce FK constraints
    return conn
```

### 5.2 Complete Table Definitions

Run all of these in `initialize_database()` called from `db.py` on first launch.

```sql
-- Users (for login)
CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT    NOT NULL UNIQUE,
    password_hash TEXT    NOT NULL,
    role          TEXT    NOT NULL DEFAULT 'teacher',   -- 'admin' or 'teacher'
    full_name     TEXT,
    created_at    TEXT    DEFAULT (datetime('now', 'localtime')),
    is_active     INTEGER DEFAULT 1
);

-- Classes
CREATE TABLE IF NOT EXISTS classes (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    name       TEXT    NOT NULL,           -- e.g., "Grade 1", "Class 10"
    section    TEXT    NOT NULL DEFAULT 'A',
    UNIQUE(name, section)
);

-- Subjects
CREATE TABLE IF NOT EXISTS subjects (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    name     TEXT    NOT NULL,             -- e.g., "Mathematics"
    code     TEXT,                         -- e.g., "MATH101"
    class_id INTEGER NOT NULL,
    FOREIGN KEY (class_id) REFERENCES classes(id) ON DELETE CASCADE,
    UNIQUE(name, class_id)
);

-- Students
CREATE TABLE IF NOT EXISTS students (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    name         TEXT    NOT NULL,
    roll_no      TEXT    NOT NULL UNIQUE,
    class_id     INTEGER NOT NULL,
    dob          TEXT,                    -- stored as YYYY-MM-DD
    gender       TEXT,                   -- 'Male', 'Female', 'Other'
    address      TEXT,
    parent_name  TEXT,
    parent_phone TEXT,
    student_phone TEXT,
    email        TEXT,
    photo_path   TEXT,                   -- relative path to photo file
    admission_date TEXT DEFAULT (date('now', 'localtime')),
    status       TEXT DEFAULT 'active',  -- 'active', 'left', 'graduated'
    created_at   TEXT DEFAULT (datetime('now', 'localtime')),
    FOREIGN KEY (class_id) REFERENCES classes(id) ON DELETE RESTRICT
);

-- Teachers
CREATE TABLE IF NOT EXISTS teachers (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    name          TEXT    NOT NULL,
    employee_id   TEXT    NOT NULL UNIQUE,
    email         TEXT,
    phone         TEXT,
    qualification TEXT,
    specialization TEXT,                 -- subject/area of expertise
    address       TEXT,
    join_date     TEXT,
    salary        REAL    DEFAULT 0.0,
    photo_path    TEXT,
    status        TEXT    DEFAULT 'active',   -- 'active', 'resigned', 'terminated'
    created_at    TEXT    DEFAULT (datetime('now', 'localtime'))
);

-- Teacher-Subject assignments
CREATE TABLE IF NOT EXISTS teacher_subjects (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    teacher_id INTEGER NOT NULL,
    subject_id INTEGER NOT NULL,
    class_id   INTEGER NOT NULL,
    FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE CASCADE,
    FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE,
    FOREIGN KEY (class_id)   REFERENCES classes(id)  ON DELETE CASCADE,
    UNIQUE(teacher_id, subject_id, class_id)
);

-- Staff (non-teaching)
CREATE TABLE IF NOT EXISTS staff (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT    NOT NULL,
    employee_id TEXT    NOT NULL UNIQUE,
    role        TEXT    NOT NULL,       -- 'Admin', 'Peon', 'Security', 'Accountant', etc.
    email       TEXT,
    phone       TEXT,
    address     TEXT,
    join_date   TEXT,
    salary      REAL    DEFAULT 0.0,
    photo_path  TEXT,
    status      TEXT    DEFAULT 'active',
    created_at  TEXT    DEFAULT (datetime('now', 'localtime'))
);

-- Attendance
CREATE TABLE IF NOT EXISTS attendance (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    person_id   INTEGER NOT NULL,
    person_type TEXT    NOT NULL,       -- 'student', 'teacher', 'staff'
    date        TEXT    NOT NULL,       -- YYYY-MM-DD
    status      TEXT    NOT NULL,       -- 'present', 'absent', 'leave', 'holiday'
    notes       TEXT,
    marked_by   INTEGER,               -- user_id who marked it
    created_at  TEXT    DEFAULT (datetime('now', 'localtime')),
    UNIQUE(person_id, person_type, date)
);

-- Exams
CREATE TABLE IF NOT EXISTS exams (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    name       TEXT    NOT NULL,        -- 'Mid Term', 'Final Term', 'Unit Test 1'
    class_id   INTEGER NOT NULL,
    exam_date  TEXT,
    max_marks  REAL    NOT NULL DEFAULT 100,
    created_at TEXT    DEFAULT (datetime('now', 'localtime')),
    FOREIGN KEY (class_id) REFERENCES classes(id) ON DELETE CASCADE
);

-- Marks
CREATE TABLE IF NOT EXISTS marks (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    exam_id    INTEGER NOT NULL,
    subject_id INTEGER NOT NULL,
    marks      REAL    NOT NULL DEFAULT 0,
    max_marks  REAL    NOT NULL DEFAULT 100,
    created_at TEXT    DEFAULT (datetime('now', 'localtime')),
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (exam_id)    REFERENCES exams(id)    ON DELETE CASCADE,
    FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE,
    UNIQUE(student_id, exam_id, subject_id)
);

-- Fee Structure (per class)
CREATE TABLE IF NOT EXISTS fee_structure (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    class_id    INTEGER NOT NULL,
    fee_type    TEXT    NOT NULL,    -- 'Monthly Tuition', 'Admission', 'Exam Fee', etc.
    amount      REAL    NOT NULL,
    due_day     INTEGER DEFAULT 10, -- Day of month fee is due
    FOREIGN KEY (class_id) REFERENCES classes(id) ON DELETE CASCADE,
    UNIQUE(class_id, fee_type)
);

-- Fee Payments
CREATE TABLE IF NOT EXISTS fee_payments (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id   INTEGER NOT NULL,
    fee_type     TEXT    NOT NULL,
    amount_due   REAL    NOT NULL,
    amount_paid  REAL    NOT NULL DEFAULT 0,
    month_year   TEXT    NOT NULL,   -- 'YYYY-MM' e.g., '2024-09'
    paid_date    TEXT,               -- YYYY-MM-DD, NULL if unpaid
    payment_mode TEXT    DEFAULT 'cash',  -- 'cash', 'bank', 'online'
    receipt_no   TEXT    UNIQUE,
    status       TEXT    DEFAULT 'pending',  -- 'paid', 'pending', 'partial'
    notes        TEXT,
    collected_by INTEGER,            -- user_id
    created_at   TEXT    DEFAULT (datetime('now', 'localtime')),
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

-- Settings (key-value store for app configuration)
CREATE TABLE IF NOT EXISTS settings (
    key   TEXT PRIMARY KEY,
    value TEXT
);
```

### 5.3 Default Data (Seed on Initialize)

```sql
-- Default admin user (password: admin123)
-- SHA-256 of 'admin123' = 240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a
INSERT OR IGNORE INTO users (username, password_hash, role, full_name)
VALUES ('admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a', 'admin', 'Administrator');

-- Default settings
INSERT OR IGNORE INTO settings (key, value) VALUES
    ('school_name',     'Bright Future School'),
    ('school_address',  '123 Education Street, City'),
    ('school_phone',    '+92-000-0000000'),
    ('school_email',    'info@school.com'),
    ('current_session', '2024-2025'),
    ('currency_symbol', 'Rs.'),
    ('date_format',     '%d-%m-%Y'),
    ('attendance_mode', 'daily');       -- 'daily' or 'period'
```

### 5.4 Indexes

```sql
CREATE INDEX IF NOT EXISTS idx_students_class    ON students(class_id);
CREATE INDEX IF NOT EXISTS idx_attendance_date   ON attendance(date);
CREATE INDEX IF NOT EXISTS idx_attendance_person ON attendance(person_id, person_type);
CREATE INDEX IF NOT EXISTS idx_marks_student     ON marks(student_id);
CREATE INDEX IF NOT EXISTS idx_marks_exam        ON marks(exam_id);
CREATE INDEX IF NOT EXISTS idx_fees_student      ON fee_payments(student_id);
CREATE INDEX IF NOT EXISTS idx_fees_month        ON fee_payments(month_year);
```

---

## 6. Module Specifications

---

### 6.1 Database Layer (`database/db.py`)

This file contains **every** database function the app needs. No raw SQL anywhere else.

#### Connection

```python
def get_connection() -> sqlite3.Connection
def initialize_database() -> None   # Creates all tables, seeds defaults
```

#### Settings

```python
def get_setting(key: str) -> str
def set_setting(key: str, value: str) -> None
def get_all_settings() -> dict
```

#### Users

```python
def get_user_by_username(username: str) -> dict | None
def add_user(username, password_hash, role, full_name) -> int
def update_user_password(user_id: int, new_hash: str) -> None
def get_all_users() -> list[dict]
def deactivate_user(user_id: int) -> None
```

#### Classes

```python
def add_class(name: str, section: str) -> int
def get_all_classes() -> list[dict]
def get_class_by_id(class_id: int) -> dict | None
def update_class(class_id, name, section) -> None
def delete_class(class_id: int) -> None
def get_class_display_name(class_id: int) -> str  # Returns "Grade 1 - A"
```

#### Subjects

```python
def add_subject(name, code, class_id) -> int
def get_subjects_by_class(class_id: int) -> list[dict]
def get_all_subjects() -> list[dict]
def update_subject(subject_id, name, code, class_id) -> None
def delete_subject(subject_id: int) -> None
```

#### Students

```python
def add_student(name, roll_no, class_id, dob, gender, address,
                parent_name, parent_phone, student_phone, email, photo_path) -> int
def get_all_students(status='active') -> list[dict]
def get_students_by_class(class_id: int) -> list[dict]
def get_student_by_id(student_id: int) -> dict | None
def search_students(query: str) -> list[dict]   # search by name or roll_no
def update_student(student_id, **kwargs) -> None
def delete_student(student_id: int) -> None
def get_student_count(status='active') -> int
```

#### Teachers

```python
def add_teacher(name, employee_id, email, phone, qualification,
                specialization, address, join_date, salary, photo_path) -> int
def get_all_teachers(status='active') -> list[dict]
def get_teacher_by_id(teacher_id: int) -> dict | None
def search_teachers(query: str) -> list[dict]
def update_teacher(teacher_id, **kwargs) -> None
def delete_teacher(teacher_id: int) -> None
def get_teacher_count() -> int
def assign_teacher_subject(teacher_id, subject_id, class_id) -> None
def get_teacher_subjects(teacher_id: int) -> list[dict]
def remove_teacher_subject(teacher_id, subject_id, class_id) -> None
```

#### Staff

```python
def add_staff(name, employee_id, role, email, phone, address,
              join_date, salary, photo_path) -> int
def get_all_staff(status='active') -> list[dict]
def get_staff_by_id(staff_id: int) -> dict | None
def search_staff(query: str) -> list[dict]
def update_staff(staff_id, **kwargs) -> None
def delete_staff(staff_id: int) -> None
def get_staff_count() -> int
```

#### Attendance

```python
def mark_attendance(person_id, person_type, date, status, notes='', marked_by=None) -> None
def get_attendance(person_id, person_type, date) -> dict | None
def get_class_attendance(class_id, date) -> list[dict]
def get_attendance_by_date_range(person_id, person_type, start_date, end_date) -> list[dict]
def get_monthly_attendance_summary(person_id, person_type, year, month) -> dict
    # Returns: {'present': 20, 'absent': 3, 'leave': 1, 'total_days': 24, 'percentage': 83.3}
def get_attendance_report(class_id, start_date, end_date) -> list[dict]
def bulk_mark_attendance(class_id, date, attendance_dict, marked_by=None) -> None
    # attendance_dict = {student_id: 'present'/'absent'/'leave', ...}
```

#### Exams & Marks

```python
def add_exam(name, class_id, exam_date, max_marks) -> int
def get_exams_by_class(class_id) -> list[dict]
def get_all_exams() -> list[dict]
def delete_exam(exam_id) -> None
def save_marks(student_id, exam_id, subject_id, marks, max_marks) -> None
def get_student_marks(student_id, exam_id) -> list[dict]
def get_class_marks(class_id, exam_id) -> list[dict]
def get_student_result_summary(student_id, exam_id) -> dict
    # Returns: {'total_marks': X, 'total_max': Y, 'percentage': Z, 'grade': 'A', 'position': 3}
def calculate_grade(percentage: float) -> str  # Returns 'A+', 'A', 'B', 'C', 'D', 'F'
```

Grade scale:
- 90–100 → A+
- 80–89  → A
- 70–79  → B
- 60–69  → C
- 50–59  → D
- Below 50 → F

#### Fees

```python
def add_fee_structure(class_id, fee_type, amount, due_day) -> int
def get_fee_structure(class_id) -> list[dict]
def update_fee_structure(fee_id, amount, due_day) -> None
def delete_fee_structure(fee_id) -> None
def create_fee_record(student_id, fee_type, amount_due, month_year) -> int
def record_fee_payment(payment_id, amount_paid, paid_date,
                       payment_mode, receipt_no, collected_by) -> None
def get_student_fees(student_id, month_year=None) -> list[dict]
def get_pending_fees(class_id=None) -> list[dict]
def get_fee_collection_summary(month_year: str) -> dict
    # Returns: {'total_due': X, 'total_collected': Y, 'pending': Z}
def generate_receipt_no() -> str  # Auto-generate e.g., "RCP-2024-001"
def generate_monthly_fees(month_year: str) -> None
    # Creates fee_payment records for all active students based on fee_structure
```

#### Dashboard Stats

```python
def get_dashboard_stats() -> dict
    # Returns:
    # {
    #   'total_students': int,
    #   'total_teachers': int,
    #   'total_staff': int,
    #   'today_student_attendance': {'present': X, 'absent': Y, 'percentage': Z},
    #   'today_teacher_attendance': {'present': X, 'absent': Y},
    #   'monthly_fee_collection': {'collected': X, 'pending': Y},
    #   'recent_admissions': list[dict],     # Last 5 students
    # }
def get_monthly_attendance_chart_data(year: int) -> dict
    # Returns monthly attendance % for chart: {'months': [...], 'percentages': [...]}
def get_class_wise_student_count() -> list[dict]
    # Returns: [{'class_name': 'Grade 1 - A', 'count': 35}, ...]
```

---

### 6.2 Utilities

#### `utils/helpers.py`

```python
import hashlib

def hash_password(password: str) -> str:
    """SHA-256 hash a password string. Returns hex digest."""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password: str, hashed: str) -> bool:
    return hash_password(password) == hashed

def format_date(date_str: str, fmt='%d-%m-%Y') -> str:
    """Convert YYYY-MM-DD to display format."""
    # Handle None and empty gracefully
    ...

def today_str() -> str:
    """Return today as YYYY-MM-DD."""
    from datetime import date
    return date.today().isoformat()

def current_month_year() -> str:
    """Return current month as YYYY-MM."""
    from datetime import date
    return date.today().strftime('%Y-%m')

def generate_employee_id(prefix='EMP') -> str:
    """Generate unique employee ID like EMP-2024-001."""
    ...

def generate_roll_no(class_id: int) -> str:
    """Generate next available roll number for a class."""
    ...

def get_age(dob_str: str) -> int:
    """Calculate age from YYYY-MM-DD date of birth."""
    ...

def save_photo(source_path: str, person_type: str, person_id: int) -> str:
    """Copy photo to assets/photos/ and return relative path."""
    ...
```

#### `utils/validators.py`

```python
def validate_required(value: str, field_name: str) -> tuple[bool, str]
def validate_phone(phone: str) -> tuple[bool, str]
def validate_email(email: str) -> tuple[bool, str]
def validate_date(date_str: str) -> tuple[bool, str]
def validate_marks(marks: str, max_marks: float) -> tuple[bool, str]
def validate_positive_number(value: str, field_name: str) -> tuple[bool, str]
def validate_roll_no(roll_no: str) -> tuple[bool, str]

# Each returns (is_valid: bool, error_message: str)
# On success: (True, "")
# On failure: (False, "Error message to show to user")
```

#### `utils/pdf_generator.py`

```python
def generate_result_card(student_id: int, exam_id: int, output_path: str) -> str:
    """Generate PDF result card. Returns path of saved file."""

def generate_fee_receipt(payment_id: int, output_path: str) -> str:
    """Generate PDF fee receipt. Returns path of saved file."""

def generate_attendance_report(class_id: int, start_date: str,
                                end_date: str, output_path: str) -> str:
    """Generate PDF attendance report for a class."""

def generate_class_result_report(class_id: int, exam_id: int, output_path: str) -> str:
    """Generate full class result sheet PDF."""
```

PDF Layout for Result Card:
- Header: School name, logo (centered)
- Sub-header: "Result Card — [Exam Name] — Session [year]"
- Student info box: Name, Roll No, Class, Section
- Marks table: Subject | Marks Obtained | Max Marks | Grade
- Summary row: Total | X | Y | —
- Footer row: Percentage: X% | Overall Grade: A | Position: 3rd
- Signature lines at bottom: Class Teacher | Principal

#### `utils/excel_exporter.py`

```python
def export_students(class_id: int | None, output_path: str) -> str
def export_attendance(class_id: int, month_year: str, output_path: str) -> str
def export_marks(class_id: int, exam_id: int, output_path: str) -> str
def export_fee_report(month_year: str, output_path: str) -> str
def export_full_database(output_path: str) -> str   # All tables in separate sheets
```

---

### 6.3 Login Window

**File:** `main.py` (LoginWindow class inside main.py)

**Window:** `CTkToplevel` is NOT used here — use `CTk` directly as the login window is the root window. Size: 400×500. Non-resizable. Centered on screen.

**Layout:**

```
┌─────────────────────────────┐
│                             │
│        [LOGO / ICON]        │  (80x80 centered)
│                             │
│    School Management        │  (heading_xl, text_primary)
│         System              │
│                             │
│ ─────────────────────────── │
│                             │
│  [Username entry]           │  (placeholder: "Enter username")
│                             │
│  [Password entry]           │  (placeholder: "Enter password", show="•")
│                             │
│  [ LOGIN ]                  │  (full-width primary button)
│                             │
│  Version 1.0.0              │  (body_sm, text_muted, centered)
│                             │
└─────────────────────────────┘
```

**Behavior:**

- On pressing `Enter` key → trigger login
- On successful login:
  - Destroy login window
  - Create and show `MainApp` window
  - Pass logged-in user data to `MainApp`
- On failed login:
  - Show red error label below password: "Invalid username or password"
  - Clear password field
  - After 3 failed attempts: disable Login button for 5 seconds with countdown label
- Password field shows "•" characters (`show="•"` parameter)

---

### 6.4 Main Application Window

**File:** `main.py` (MainApp class)

**Window:** `CTk`. Size: 1200×750 minimum. Resizable.

**Layout Structure:**

```
┌──────────────────────────────────────────────────────┐
│  SIDEBAR (220px)    │  MAIN CONTENT AREA             │
│                     │  (fills remaining space)       │
│  [Logo + App name]  │                                │
│                     │  ┌──────────────────────────┐  │
│  ● Dashboard        │  │  TOP BAR (60px)          │  │
│  ● Students         │  │  [Page Title]  [User]    │  │
│  ● Teachers         │  └──────────────────────────┘  │
│  ● Staff            │                                │
│  ● Attendance       │  ┌──────────────────────────┐  │
│  ● Marks            │  │  ACTIVE MODULE FRAME     │  │
│  ● Fees             │  │  (fills remaining space) │  │
│  ● Classes          │  │                          │  │
│  ● Reports          │  └──────────────────────────┘  │
│  ● Settings         │                                │
│                     │                                │
│  [Logout button]    │                                │
└──────────────────────────────────────────────────────┘
```

**MainApp class responsibilities:**

```python
class MainApp(ctk.CTk):
    def __init__(self, user_data: dict):
        # user_data = {'id': 1, 'username': 'admin', 'role': 'admin', 'full_name': '...'}
        ...

    def setup_layout(self):
        # Create sidebar + content area frames
        ...

    def show_frame(self, module_name: str):
        # Destroy current active frame
        # Instantiate and show the new module frame
        # Update sidebar active state
        # Update top bar title
        ...

    def on_logout(self):
        # Confirm logout, destroy main window, show login window again
        ...
```

**Sidebar Nav Items (in order):**

| Label        | Module Class    | Icon file        |
|--------------|-----------------|------------------|
| Dashboard    | DashboardFrame  | dashboard.png    |
| Students     | StudentsFrame   | students.png     |
| Teachers     | TeachersFrame   | teachers.png     |
| Staff        | StaffFrame      | staff.png        |
| Attendance   | AttendanceFrame | attendance.png   |
| Marks        | MarksFrame      | marks.png        |
| Fees         | FeesFrame       | fees.png         |
| Classes      | ClassesFrame    | classes.png      |
| Reports      | ReportsFrame    | reports.png      |
| Settings     | SettingsFrame   | settings.png     |

**Default frame on login:** Dashboard

**Active nav item:** Highlight with `accent_green` background, left border accent

**Teacher role restriction:** Hide "Settings" and "Classes" nav items if `user['role'] == 'teacher'`

---

### 6.5 Dashboard (`modules/dashboard.py`)

**Class:** `DashboardFrame(ctk.CTkFrame)`

**Layout:**

```
┌─────────────────────────────────────────────────────────────┐
│  DASHBOARD                    [Today's Date]                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │ Students │  │ Teachers │  │  Staff   │  │Today     │  │
│  │   450    │  │   32     │  │   15     │  │Attendance│  │
│  │  active  │  │  active  │  │  active  │  │  92%     │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
│                                                             │
│  ┌─────────────────────────┐  ┌─────────────────────────┐  │
│  │ ATTENDANCE CHART        │  │ CLASS DISTRIBUTION      │  │
│  │ (line chart, monthly    │  │ (bar chart, students    │  │
│  │  attendance % per month)│  │  per class)             │  │
│  └─────────────────────────┘  └─────────────────────────┘  │
│                                                             │
│  ┌─────────────────────────┐  ┌─────────────────────────┐  │
│  │ FEE SUMMARY (this month)│  │ RECENT ADMISSIONS       │  │
│  │ Collected: Rs. 125,000  │  │ [mini table: last 5]    │  │
│  │ Pending:   Rs. 35,000   │  │                         │  │
│  └─────────────────────────┘  └─────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Stats Cards:** 4 equal-width cards in a grid. Each card has:
- Icon (emoji or small text icon)
- Big number (heading_lg, accent_blue)
- Label (body_md, text_secondary)
- Sub-label (body_sm, text_muted)

**Charts:** Use `matplotlib` with `FigureCanvasTkAgg` to embed charts. Use dark background (`#1a1a2e`), white text, blue line color.

**Refresh:** Add a "Refresh" button in the top-right corner that reloads all stats.

---

### 6.6 Student Management (`modules/students.py`)

**Class:** `StudentsFrame(ctk.CTkFrame)`

**Layout:**

```
┌─────────────────────────────────────────────────────────────┐
│  STUDENT MANAGEMENT                                         │
├─────────────────────────────────────────────────────────────┤
│  [Search: name or roll no]   [Class filter ▼]  [+ Add Student] │
├─────────────────────────────────────────────────────────────┤
│  TABLE:                                                     │
│  # | Roll No | Name | Class | Gender | Parent Phone | Status │
│  ──|─────────|──────|───────|────────|──────────────|────── │
│  1 | 001     | Ali  | Gr.1-A| Male   | 0300-1234567 | Active│
│  2 | 002     | Sara | Gr.1-A| Female | 0312-9876543 | Active│
│  ...                                                        │
│  [← Prev]  Page 1 of 5  [Next →]       [Export Excel]      │
└─────────────────────────────────────────────────────────────┘
```

**Table implementation:**
- Use `CTkScrollableFrame` with custom row widgets
- 50 rows per page, with prev/next pagination
- Each row has: row data cells + [View] [Edit] [Delete] buttons at the end
- Alternating row background colors for readability

**Add/Edit Dialog (`CTkToplevel`, size 600×700):**

Fields:
```
Full Name*          [text entry]
Roll Number*        [text entry, auto-suggest next available]
Class*              [CTkComboBox — populated from classes table]
Date of Birth       [DateEntry from tkcalendar]
Gender*             [CTkSegmentedButton: Male / Female / Other]
Address             [CTkTextbox, 3 lines]
Parent/Guardian Name [text entry]
Parent Phone*       [text entry]
Student Phone       [text entry]
Email               [text entry]
Photo               [CTkButton → file dialog → preview thumbnail]
Status              [CTkComboBox: Active / Left / Graduated]
```

Fields marked * are required. Validate on Save.

**View Dialog (`CTkToplevel`, size 500×600):**
- Read-only display of all student info
- Photo displayed (100x100)
- "Edit" and "Close" buttons at bottom

**Delete:** Show `ConfirmDialog` → "Delete student [Name]? This will also delete their attendance, marks, and fee records." If confirmed, soft-delete (set `status = 'deleted'`) or hard delete based on setting.

**Search:** Real-time search as user types (use `.trace()` on `StringVar`). Filter by name OR roll number.

**Class filter:** CTkComboBox with "All Classes" + list of classes. Filtering is client-side (re-query on selection change).

---

### 6.7 Teacher Management (`modules/teachers.py`)

**Class:** `TeachersFrame(ctk.CTkFrame)`

Same table/CRUD pattern as Students.

**Table columns:** # | Emp ID | Name | Specialization | Phone | Join Date | Status

**Add/Edit Dialog fields:**
```
Full Name*           [text entry]
Employee ID*         [text entry, auto-generate button next to it]
Email                [text entry]
Phone*               [text entry]
Qualification        [text entry, e.g., "M.Ed", "B.Sc"]
Specialization       [text entry, e.g., "Mathematics"]
Address              [CTkTextbox]
Join Date            [DateEntry]
Monthly Salary       [text entry, numbers only]
Photo                [file picker + preview]
Status               [CTkComboBox: Active / Resigned / Terminated]
```

**Subject Assignment Tab:**
Inside the View/Edit dialog, add a second tab "Assigned Subjects":
- List of currently assigned (Class → Subject) pairs
- [Assign New] button → dropdown: select Class, then Subject → [Assign]
- [Remove] button next to each assignment

---

### 6.8 Staff Management (`modules/staff.py`)

**Class:** `StaffFrame(ctk.CTkFrame)`

Same table/CRUD pattern as Teachers.

**Table columns:** # | Emp ID | Name | Role | Phone | Salary | Status

**Add/Edit Dialog fields:**
```
Full Name*           [text entry]
Employee ID*         [text entry, auto-generate]
Role*                [CTkComboBox: Admin / Accountant / Peon / Security / Driver / Cook / Other]
Email                [text entry]
Phone*               [text entry]
Address              [CTkTextbox]
Join Date            [DateEntry]
Monthly Salary       [text entry]
Photo                [file picker + preview]
Status               [CTkComboBox: Active / Resigned / Terminated]
```

---

### 6.9 Class & Subject Management (`modules/classes.py`)

**Class:** `ClassesFrame(ctk.CTkFrame)`

**Layout (two panels side by side):**

```
┌────────────────────────────────────────────────────────┐
│  CLASSES & SUBJECTS                                    │
├────────────────────┬───────────────────────────────────┤
│  CLASSES           │  SUBJECTS (for selected class)   │
│  [+ Add Class]     │  [+ Add Subject]                 │
│  ─────────────     │  ─────────────────────────────── │
│  Grade 1 - A  [x]  │  Mathematics         [x]         │
│  Grade 1 - B  [x]  │  English             [x]         │
│  Grade 2 - A  [x]  │  Science             [x]         │
│  ...               │  Urdu                [x]         │
│                    │  ...                             │
└────────────────────┴───────────────────────────────────┘
```

**Class entry dialog:**
- Class Name (e.g., "Grade 1", "Class 10")
- Section (e.g., "A", "B")
- [Save]

**Subject entry dialog:**
- Subject Name*
- Subject Code (optional, e.g., "MATH101")
- Class (auto-selected based on left panel selection)
- [Save]

**Delete class:** Check if students are enrolled → warn user, block delete if students exist.

---

### 6.10 Attendance Management (`modules/attendance.py`)

**Class:** `AttendanceFrame(ctk.CTkFrame)`

**Layout with tabs (`CTkTabview`):**

**Tab 1: Mark Attendance**

```
┌─────────────────────────────────────────────────────┐
│  Mark Attendance                                    │
│  Class: [dropdown ▼]   Date: [DateEntry]  [Load]  │
├─────────────────────────────────────────────────────┤
│  [Mark All Present]   [Mark All Absent]             │
│  ──────────────────────────────────────────────── │
│  Roll | Name         | Status      | Notes          │
│  001  | Ahmed Ali    | [P][A][L]   | [___________]  │
│  002  | Sara Khan    | [P][A][L]   | [___________]  │
│  ...                                               │
│                                  [Save Attendance] │
└─────────────────────────────────────────────────────┘
```

Status buttons [P][A][L] are `CTkSegmentedButton` with values:
- P = Present (green)
- A = Absent (red)
- L = Leave (orange)

When [Load] is clicked: fetch students for selected class. If attendance already marked for that date, pre-fill existing status. [Save Attendance] calls `bulk_mark_attendance()`.

**Tab 2: View Attendance**

```
  Student: [search/dropdown]  Date Range: [from] to [to]  [Search]
  ──────────────────────────────────────────────────────
  TABLE: Date | Status | Notes
  ──────────────────────────────────────────────────────
  Summary: Present: 22  Absent: 3  Leave: 1  %: 88.0%
  [Export PDF]  [Export Excel]
```

**Tab 3: Staff Attendance**

Same as Mark Attendance but for teachers and staff combined. Single dropdown: "Teachers" / "Staff" to toggle which list loads.

---

### 6.11 Marks & Results (`modules/marks.py`)

**Class:** `MarksFrame(ctk.CTkFrame)`

**Layout with tabs (`CTkTabview`):**

**Tab 1: Enter Marks**

```
  Class: [▼]   Exam: [▼]   [+ New Exam]   [Load]
  ──────────────────────────────────────────────────
  TABLE — one row per student, one column per subject
  Roll | Name   | Math  | English | Science | Total
  001  | Ahmed  | [__]  | [__]    | [__]    | –
  002  | Sara   | [__]  | [__]    | [__]    | –
  ...
  Max Marks:    | 100   | 100     | 100     |
  [Save All Marks]
```

Each marks cell is a `CTkEntry` (width=60). Total column auto-calculates on entry focus-out. Entry turns red if value > max_marks.

**New Exam Dialog:**
- Exam Name*
- Class*
- Exam Date
- Default Max Marks (applied to all subjects, editable per subject in table)
- [Create]

**Tab 2: Results**

```
  Class: [▼]   Exam: [▼]   [View Results]
  ──────────────────────────────────────────────────
  TABLE: Rank | Roll | Name | Subj1 | Subj2 | ... | Total | % | Grade
  1    | 005  | Ali  | 95   | 88    | ...   | 450  | 90% | A+
  2    | 002  | Sara | 88   | 92    | ...   | 440  | 88% | A
  ...
  [Export PDF]   [Generate Report Cards]   [Export Excel]
```

[Generate Report Cards] → generates individual PDF for each student, saves to a folder, shows "Done: 45 cards saved to /reports/Grade1_A_MidTerm/"

---

### 6.12 Fee Management (`modules/fees.py`)

**Class:** `FeesFrame(ctk.CTkFrame)`

**Layout with tabs (`CTkTabview`):**

**Tab 1: Fee Structure**

```
  Class: [▼]   [Load]   [+ Add Fee Type]
  ──────────────────────────────────────────────────
  Fee Type           | Amount    | Due Day | Actions
  Monthly Tuition    | Rs. 3,500 | 10      | [Edit][Del]
  Exam Fee           | Rs. 500   | 5       | [Edit][Del]
  ...
```

**Tab 2: Collect Fee**

```
  Student: [search entry — type name or roll no]   [Search]
  ──────────────────────────────────────────────────
  Student: Ahmed Ali   Class: Grade 6 - A   Roll: 045
  ──────────────────────────────────────────────────
  Month: [YYYY-MM ▼]   [Load Dues]
  ──────────────────────────────────────────────────
  Fee Type         | Due    | Paid  | Balance | Status
  Monthly Tuition  | 3,500  | [___] | 3,500   | Pending
  Exam Fee         | 500    | [___] | 500     | Pending
  ──────────────────────────────────────────────────
  Total Due: Rs. 4,000   Payment Mode: [Cash ▼]
  [Mark as Paid — Full]   [Save Partial Payment]   [Print Receipt]
```

**Tab 3: Fee Reports**

```
  Month: [▼]   Class: [All ▼]   [Load Report]
  ──────────────────────────────────────────────────
  Summary: Total Due: 450,000 | Collected: 380,000 | Pending: 70,000
  ──────────────────────────────────────────────────
  TABLE: Roll | Name | Class | Due | Paid | Balance | Status
  ...
  [Export Excel]   [Export PDF]
  ──────────────────────────────────────────────────
  Pending Defaulters List:
  [Roll | Name | Class | Months Overdue | Amount]
```

---

### 6.13 Reports (`modules/reports.py`)

**Class:** `ReportsFrame(ctk.CTkFrame)`

**Layout — Cards grid:**

```
┌──────────────────────────────────────────────────────────────┐
│  REPORTS & EXPORTS                                           │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ 📋 Student   │  │ 👥 Attendance│  │ 📝 Results   │      │
│  │ List         │  │ Report       │  │ Report       │      │
│  │ [Export]     │  │ [Export]     │  │ [Export]     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ 💰 Fee       │  │ 👩‍🏫 Teacher  │  │ 💾 Full DB   │      │
│  │ Report       │  │ List         │  │ Backup       │      │
│  │ [Export]     │  │ [Export]     │  │ [Export]     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                              │
│  Each card has filter options that expand when clicked.      │
└──────────────────────────────────────────────────────────────┘
```

Each report card expands (toggle) to show filter options (date range, class, exam, etc.), then [Generate PDF] and [Export Excel] buttons.

---

### 6.14 Settings (`modules/settings.py`)

**Class:** `SettingsFrame(ctk.CTkFrame)`
**Access:** Admin only

**Layout with tabs:**

**Tab 1: School Info**
```
School Name:      [text entry]
School Address:   [text area]
Phone:            [text entry]
Email:            [text entry]
Current Session:  [text entry, e.g. "2024-2025"]
Currency Symbol:  [text entry, e.g. "Rs."]
Date Format:      [dropdown: DD-MM-YYYY / MM-DD-YYYY / YYYY-MM-DD]
[Save Settings]
```

**Tab 2: User Management** (admin only)
```
[+ Add User]
TABLE: Username | Role | Full Name | Status | Actions[Edit][Deactivate]
```
Add User dialog: Username, Password, Confirm Password, Role, Full Name

**Tab 3: Change Password**
```
Current Password:  [entry, show=•]
New Password:      [entry, show=•]
Confirm Password:  [entry, show=•]
[Update Password]
```

**Tab 4: Backup & Restore**
```
Database File: database/school.db
[Create Backup Now] → copies school.db to school_backup_YYYYMMDD.db
[Restore from Backup] → file picker, opens .db file
```

---

## 7. Reusable Components

### `components/sidebar.py` — `Sidebar(CTkFrame)`

```python
class Sidebar(ctk.CTkFrame):
    def __init__(self, parent, nav_callback, user_data):
        # nav_callback(module_name) is called when a nav item is clicked
        # Renders logo, school name, all nav items, logout button
        ...

    def set_active(self, module_name: str):
        # Highlights the active nav item
        ...
```

### `components/data_table.py` — `DataTable(CTkScrollableFrame)`

```python
class DataTable(ctk.CTkScrollableFrame):
    def __init__(self, parent, columns: list[dict], data: list[dict],
                 on_view=None, on_edit=None, on_delete=None, **kwargs):
        # columns = [{'key': 'name', 'label': 'Full Name', 'width': 150}, ...]
        # data = list of dicts
        # Renders header row + data rows with action buttons
        ...

    def update_data(self, data: list[dict]):
        # Clear and re-render rows
        ...
```

### `components/confirm_dialog.py` — `ConfirmDialog(CTkToplevel)`

```python
class ConfirmDialog(ctk.CTkToplevel):
    def __init__(self, parent, title: str, message: str,
                 on_confirm: callable, on_cancel: callable = None):
        # Shows title + message + [Yes, Confirm] + [Cancel]
        # Calls on_confirm() if confirmed, on_cancel() if cancelled
        # Auto-closes after choice
        ...
```

### `components/form_dialog.py` — `FormDialog(CTkToplevel)`

```python
class FormDialog(ctk.CTkToplevel):
    def __init__(self, parent, title: str, fields: list[dict],
                 on_save: callable, initial_data: dict = None):
        # fields = [
        #   {'key': 'name', 'label': 'Full Name', 'type': 'entry', 'required': True},
        #   {'key': 'gender', 'label': 'Gender', 'type': 'segmented',
        #    'values': ['Male', 'Female', 'Other']},
        #   {'key': 'dob', 'label': 'Date of Birth', 'type': 'date'},
        #   {'key': 'notes', 'label': 'Notes', 'type': 'textbox', 'height': 80},
        #   {'key': 'class_id', 'label': 'Class', 'type': 'combobox',
        #    'options': [{'label': 'Grade 1-A', 'value': 1}, ...]},
        # ]
        # initial_data populates fields for "Edit" mode
        # on_save(data: dict) is called with validated form data
        ...

    def validate_and_save(self):
        # Validates all required fields, calls on_save(data) if valid
        # Shows red error messages below invalid fields
        ...
```

---

## 8. Build Order

**Build in this exact order.** Each step must be complete and tested before moving to the next.

### Phase 1: Foundation

```
Step 1:  Create full folder structure with all __init__.py files
Step 2:  Create requirements.txt and install all dependencies
Step 3:  Write database/db.py — connection, initialize_database(), all schema SQL
Step 4:  Write utils/helpers.py — all utility functions
Step 5:  Write utils/validators.py — all validation functions
Step 6:  Test: run python -c "from database.db import initialize_database; initialize_database()"
         → school.db should be created with all tables
```

### Phase 2: App Shell

```
Step 7:  Write components/confirm_dialog.py
Step 8:  Write components/data_table.py
Step 9:  Write components/sidebar.py
Step 10: Write main.py LoginWindow class
Step 11: Write main.py MainApp class (shell only — no modules yet, just layout)
Step 12: Test: python main.py → login window appears, login with admin/admin123 →
         main window opens with sidebar
```

### Phase 3: Core Data Modules

```
Step 13: Write modules/classes.py — ClassesFrame
Step 14: Test: Classes frame loads, can add/edit/delete classes and subjects
Step 15: Write modules/students.py — StudentsFrame
Step 16: Test: Can add student (requires at least one class to exist)
Step 17: Write modules/teachers.py — TeachersFrame
Step 18: Write modules/staff.py — StaffFrame
Step 19: Test: All three person-type modules working
```

### Phase 4: Operations Modules

```
Step 20: Write modules/attendance.py — AttendanceFrame
Step 21: Test: Can mark attendance for a class, view attendance history
Step 22: Write db.py exam/marks functions (add_exam, save_marks, get_class_marks, etc.)
Step 23: Write modules/marks.py — MarksFrame
Step 24: Test: Can create exam, enter marks, view results table
Step 25: Write db.py fee functions
Step 26: Write modules/fees.py — FeesFrame
Step 27: Test: Can add fee structure, collect fee, view reports
```

### Phase 5: Dashboard & Reports

```
Step 28: Write db.py dashboard functions (get_dashboard_stats, chart data)
Step 29: Write modules/dashboard.py — DashboardFrame (with charts)
Step 30: Write utils/pdf_generator.py — all PDF functions
Step 31: Write utils/excel_exporter.py — all Excel functions
Step 32: Write modules/reports.py — ReportsFrame
Step 33: Test: Generate PDF result card, fee receipt, attendance report
```

### Phase 6: Settings & Polish

```
Step 34: Write modules/settings.py — SettingsFrame
Step 35: Add school name from settings to sidebar header
Step 36: Add toast notifications (success/error messages at bottom of screen)
Step 37: Add keyboard shortcuts (Ctrl+F for search, Escape to close dialogs)
Step 38: Final UI polish — consistent spacing, fonts, colors
Step 39: Test all modules end-to-end
```

### Phase 7: Packaging

```
Step 40: Test with sample data (add 10 students, 3 teachers, mark attendance, enter marks)
Step 41: Run PyInstaller (see Section 11)
Step 42: Test the .exe on a clean PC (one without Python installed)
```

---

## 9. requirements.txt

```
customtkinter>=5.2.0
matplotlib>=3.7.0
reportlab>=4.0.0
openpyxl>=3.1.0
Pillow>=10.0.0
tkcalendar>=1.6.1
pyinstaller>=6.0.0
```

---

## 10. Entry Point — main.py

```python
"""
main.py — School Management System entry point
Run with: python main.py
"""
import customtkinter as ctk
import sys
import os

# Setup appearance before any window is created
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Ensure database folder exists
os.makedirs("database", exist_ok=True)
os.makedirs("assets/photos", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# Initialize database (creates tables if not exist)
from database.db import initialize_database
initialize_database()

# Import modules
from modules.dashboard  import DashboardFrame
from modules.students   import StudentsFrame
from modules.teachers   import TeachersFrame
from modules.staff      import StaffFrame
from modules.attendance import AttendanceFrame
from modules.marks      import MarksFrame
from modules.fees       import FeesFrame
from modules.classes    import ClassesFrame
from modules.reports    import ReportsFrame
from modules.settings   import SettingsFrame
from components.sidebar import Sidebar


class LoginWindow(ctk.CTk):
    """Root window — login screen."""
    ...


class MainApp(ctk.CTk):
    """Root window — main application after login."""

    MODULE_MAP = {
        "Dashboard":  DashboardFrame,
        "Students":   StudentsFrame,
        "Teachers":   TeachersFrame,
        "Staff":      StaffFrame,
        "Attendance": AttendanceFrame,
        "Marks":      MarksFrame,
        "Fees":       FeesFrame,
        "Classes":    ClassesFrame,
        "Reports":    ReportsFrame,
        "Settings":   SettingsFrame,
    }

    def __init__(self, user_data: dict):
        ...


if __name__ == "__main__":
    app = LoginWindow()
    app.mainloop()
```

---

## 11. Packaging with PyInstaller

### 11.1 Build Command

Run from inside the `school_management/` folder:

```bash
pyinstaller \
  --name "SchoolManagementSystem" \
  --onefile \
  --windowed \
  --icon "assets/logo.ico" \
  --add-data "assets;assets" \
  --add-data "database;database" \
  --hidden-import "customtkinter" \
  --hidden-import "PIL._tkinter_finder" \
  --hidden-import "tkcalendar" \
  --hidden-import "babel.numbers" \
  main.py
```

On Windows use `;` as path separator. On macOS/Linux use `:`.

### 11.2 Important Notes

- `school.db` is **NOT included** in the `.exe`. It is created fresh on first run in the same directory as the `.exe`.
- The `assets/` folder IS included via `--add-data`. Access assets using:

```python
import sys, os

def get_asset_path(relative_path: str) -> str:
    """Get absolute path for assets — works for both dev and PyInstaller .exe."""
    if hasattr(sys, '_MEIPASS'):
        # Running as .exe
        base = sys._MEIPASS
    else:
        # Running as script
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, relative_path)
```

Use `get_asset_path("assets/logo.png")` everywhere instead of hardcoded paths.

### 11.3 Output

After running PyInstaller:
- `dist/SchoolManagementSystem.exe` — this is the file to distribute
- Share this single `.exe` file
- On first run, it creates `school.db` in the same folder
- User double-clicks the `.exe`, login appears

---

## 12. Validation Rules

Apply these in `utils/validators.py` and call before saving to DB:

| Field           | Rule                                               |
|-----------------|----------------------------------------------------|
| Full Name       | Required, min 2 chars, max 100 chars               |
| Roll Number     | Required, alphanumeric + hyphens, unique in class  |
| Employee ID     | Required, format EMP-YYYY-NNN, unique              |
| Phone           | 10–13 digits, may include + and - and spaces       |
| Email           | Valid email format (contains @ and .), optional    |
| Date of Birth   | Valid date, not in future, person must be <25 years old (students) |
| Join Date       | Valid date, not in future                          |
| Salary          | Positive number, max 10 digits                     |
| Marks           | Non-negative float, ≤ max_marks for that subject   |
| Fee Amount      | Positive float, max 7 digits                       |
| Password        | Min 6 characters                                   |
| Class Name      | Required, no special characters                    |
| Subject Name    | Required, min 2 chars                              |

Validation error messages must be:
- Specific: "Phone number must be 10-13 digits" not "Invalid phone"
- Shown in red label directly below the offending field in dialogs
- All errors shown at once, not one at a time

---

## 13. Error Handling Guidelines

### 13.1 Database Errors

Wrap ALL database calls in try/except:

```python
try:
    result = db.add_student(...)
    show_success("Student added successfully!")
except sqlite3.IntegrityError as e:
    if "UNIQUE constraint" in str(e):
        show_error("Roll number already exists. Please use a different one.")
    else:
        show_error(f"Database error: {e}")
except Exception as e:
    show_error(f"Unexpected error: {e}")
    # Log to a file: logs/error.log
```

### 13.2 File Operations

Wrap PDF/Excel generation in try/except. If it fails, show error message with the error detail. Never crash silently.

### 13.3 User-Facing Messages

Use a `show_toast(parent, message, type)` function that:
- Shows a small floating label at the bottom of the main window
- `type = 'success'` → green background
- `type = 'error'` → red background
- `type = 'warning'` → orange background
- Auto-dismisses after 3 seconds
- Never blocks the UI (not a modal)

```python
def show_toast(root: ctk.CTk, message: str, msg_type: str = 'success'):
    toast = ctk.CTkLabel(root, text=message, ...)
    toast.place(relx=0.5, rely=0.95, anchor='center')
    root.after(3000, toast.destroy)
```

### 13.4 Empty States

When a table/list has no data, show a centered message:
- "No students found. Add your first student using the button above."
- Use emoji + text: "📭 No records found"
- Style: `text_muted` color, `heading_md` font

---

## 14. Edge Cases & Notes

### Critical

1. **First run:** `school.db` does not exist → `initialize_database()` creates it with defaults.
2. **Default login:** `admin` / `admin123` — must be seeded on first run. Prompt admin to change password on first login (check `settings` table for `first_run` key).
3. **Deleting a class with students:** Block the delete with error: "Cannot delete class — X students are enrolled."
4. **Marking attendance twice:** `UNIQUE(person_id, person_type, date)` prevents duplicates. If re-loading attendance for an already-marked date, pre-fill existing values.
5. **Generating fee records:** `generate_monthly_fees()` should be idempotent (safe to run multiple times — use `INSERT OR IGNORE`).

### UI

6. **CTkToplevel** windows must call `.grab_set()` to make them modal.
7. **CTkToplevel** windows must call `.lift()` and `.focus_force()` after creation to ensure they appear on top.
8. **Photo upload:** Copy photo to `assets/photos/student_{id}_{timestamp}.jpg`. Display as 100×100 thumbnail using `Pillow` → `CTkImage`.
9. **Scrollable tables:** Always use `CTkScrollableFrame`, not `tk.Canvas` with scrollbar.
10. **Window centering:** Center both login and main windows on screen:
    ```python
    window.update_idletasks()
    x = (window.winfo_screenwidth() // 2) - (width // 2)
    y = (window.winfo_screenheight() // 2) - (height // 2)
    window.geometry(f"{width}x{height}+{x}+{y}")
    ```

### Performance

11. **Large data sets:** Use pagination (50 rows per page) in all tables.
12. **Charts:** Generate matplotlib figures in the main thread (Tkinter is not thread-safe). If charts are slow, generate on dashboard load and cache.
13. **Search:** Debounce search input — wait 300ms after last keypress before querying (use `after()` on StringVar trace).

### Packaging

14. **customtkinter assets:** PyInstaller may miss customtkinter's internal asset folder. Add this to the build command if themes don't load:
    ```
    --add-data "path/to/customtkinter;customtkinter"
    ```
    Find the path with: `python -c "import customtkinter; print(customtkinter.__file__)"`
15. **tkcalendar / babel:** Add `--hidden-import "babel.numbers"` to PyInstaller or DateEntry will crash.
16. **Database path:** Never use relative paths for DB after packaging. Always use `os.path.dirname(sys.executable)` for the `.exe` output dir and `os.path.dirname(os.path.abspath(__file__))` for dev.

---

## Quick Reference

```
Default Login:    Username: admin   |   Password: admin123
Database:         database/school.db (auto-created)
Photos stored:    assets/photos/
Reports saved:    reports/
Log files:        logs/error.log
Entry point:      python main.py
Build exe:        pyinstaller --onefile --windowed main.py (see Section 11 for full command)
```

---

*End of Architecture Document — v1.0*
*Build this project exactly as specified. Every section is load-bearing.*
