# School Management System (SMS) — Instructional Context & Development Guidelines

Welcome! This document serves as the foundational instruction manual (`GEMINI.md`) for the **School Management System (SMS)** project. Any AI agent or developer working in this workspace must strictly adhere to the guidelines, constraints, and instructions defined here.

---

## 1. Project Overview & Architecture

The School Management System is an offline-first, standalone Windows desktop application designed to manage school operations.

### Key Characteristics
- **Language:** Python 3.10+
- **GUI Framework:** CustomTkinter (`customtkinter`) for modern, dark-themed widgets.
- **Database:** SQLite3 (`sqlite3`), embedded locally as a single `school.db` file in the database directory.
- **Charts/Dashboard:** Matplotlib for visual indicators and statistical charts.
- **Reporting:** ReportLab for generating professional PDF result cards and receipts; OpenPyXL for exporting data to Excel (.xlsx).
- **Architecture Pattern:** Modular layout where navigation switches frames within a single primary window. Dialogs are rendered as modal popups using `CTkToplevel`.
- **Target Distribution:** Packaged as a single standalone executable (`.exe`) via PyInstaller.

---

## 2. Directory Structure & Layout

All source code must be placed within a `school_management` module directory or root structure exactly as follows:

```
school_management/
│
├── main.py                          # Entry point — runs login, then main app
├── requirements.txt
├── README.md
│
├── database/
│   ├── __init__.py                  # Empty package marker
│   ├── db.py                        # Database connection, init, and CRUD operations
│   └── school.db                    # Auto-created SQLite DB file (ignore from git)
│
├── modules/
│   ├── __init__.py                  # Empty package marker
│   ├── dashboard.py                 # Dashboard frame and charts
│   ├── students.py                  # Student management view
│   ├── teachers.py                  # Teacher management view
│   ├── staff.py                     # Non-teaching staff management view
│   ├── attendance.py                # Student/staff attendance module
│   ├── marks.py                     # Exam and marks entry module
│   ├── fees.py                      # Fee structure & collection module
│   ├── classes.py                   # Class and subject management module
│   ├── reports.py                   # Reports and exports console
│   └── settings.py                  # Application settings (school details, backups)
│
├── utils/
│   ├── __init__.py                  # Empty package marker
│   ├── pdf_generator.py             # PDF generation utilities (ReportLab)
│   ├── excel_exporter.py            # Excel export utilities (OpenPyXL)
│   ├── validators.py                # Input validation functions
│   └── helpers.py                   # Shared utilities & helpers
│
├── components/
│   ├── __init__.py                  # Empty package marker
│   ├── sidebar.py                   # Navigation panel component
│   ├── data_table.py                # Reusable CTkScrollableFrame-based grid
│   ├── form_dialog.py               # Reusable add/edit dialog base class
│   └── confirm_dialog.py            # Yes/No confirmation modal dialog
│
└── assets/
    ├── logo.png                     # App logo (256x256 PNG placeholder)
    ├── logo.ico                     # App icon (for PyInstaller executable)
    └── icons/                       # 24x24 sidebar module icons (PNG)
```

*Note: All subdirectory packages must contain an empty `__init__.py` file to maintain compatibility with PyInstaller's packaging environment.*

---

## 3. Building and Running

### 3.1 Installation of Dependencies
Use the `requirements.txt` file to install the required libraries:
```bash
pip install -r requirements.txt
```

#### Dependencies List (`requirements.txt`):
```text
customtkinter>=5.2.0
matplotlib>=3.7.0
reportlab>=4.0.0
openpyxl>=3.1.0
Pillow>=10.0.0
tkcalendar>=1.6.1
pyinstaller>=6.0.0
```

### 3.2 Running the Application
Run the main script directly:
```bash
python main.py
```

### 3.3 Database Seeding & Initialization
The SQLite database `school.db` is initialized on the first run of `main.py` using `database/db.py` -> `initialize_database()`. The system must auto-seed the default administrator credentials:
- **Default Username:** `admin`
- **Default Password:** `admin123`
The system must prompt the user to change this password on their very first login (controlled by a `first_run` configuration flag in the `settings` table).

### 3.4 Packaging Command (PyInstaller)
To package the app into a standalone `.exe`, execute PyInstaller from inside the project directory:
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
*Note: The actual `school.db` database must NOT be compiled into the executable; it should be created dynamically in the executable's execution directory.*

### 3.5 Testing Guidelines
No automated test suite has been pre-configured yet.
- **TODO:** Set up unit and integration tests using `pytest` inside a `tests/` directory to validate validators, database CRUD helper operations, and utility logic.
- To execute tests once configured:
```bash
pytest
```

---

## 4. Development Conventions & Guidelines

Developers must adhere to these structural, stylistic, and validation rules:

### 4.1 Design System

- **Appearance Mode:** Force `"dark"` mode globally at startup: `ctk.set_appearance_mode("dark")`.
- **Primary Color Palette:**
  - Backgrounds: Primary `"#1a1a2e"`, Secondary `"#16213e"`, Card `"#0f3460"`, Input `"#1e1e3a"`.
  - Accents: Blue `"#4a9eff"` (Primary action), Green `"#2ecc71"` (Success/Active), Red `"#e74c3c"` (Delete/Danger), Orange `"#f39c12"` (Warning/Pending), Purple `"#9b59b6"` (Secondary).
- **Typography:**
  - Window Title: `("Segoe UI", 28, "bold")`
  - Section Headers: `("Segoe UI", 20, "bold")`
  - Cards & Table Headers: `("Segoe UI", 16, "bold")` or `("Segoe UI", 14, "bold")`
  - Body & Table Cells: `("Segoe UI", 12)`
- **Widget Sizing:**
  - Standard button height: `36` px (corner radius `8`)
  - Standard input height: `36` px (corner radius `8`)
  - Table row height: `40` px

### 4.2 Data Validation Rules (`utils/validators.py`)
All inputs must be validated before writing to the database:
- **Full Name:** Required, 2-100 characters.
- **Roll Number:** Required, alphanumeric + hyphens, unique in class.
- **Employee ID:** Required, format `EMP-YYYY-NNN`, unique.
- **Phone:** 10–13 digits (may include `+`, `-`, and spaces).
- **Email:** Valid email format (optional).
- **Date of Birth:** Valid format, not in future, students must be < 25 years old.
- **Salary / Fee Amount:** Positive numbers.
- **Password:** Minimum 6 characters.

*Error Presentation:* Validation error labels must be presented in red text immediately underneath the invalid input field, and multiple validation errors must be highlighted simultaneously, rather than one by one.

### 4.3 Error Handling Protocols
- **Database Calls:** Must always be wrapped in `try-except` blocks. Gracefully intercept SQLite constraints (e.g., `sqlite3.IntegrityError` for unique constraints) and present actionable, user-friendly instructions.
- **File Operations:** Wrap all PDF/Excel creation logic in try-except. Display error details explicitly instead of silent failures.
- **Non-blocking Notifications:** Use a lightweight "Toast" notification (green/red/orange depending on status) that appears at the bottom center of the main window and fades after 3 seconds, rather than modal popups for simple updates.
- **Empty States:** When lists or tables are empty, center an emoji + message (e.g., "📭 No records found. Add your first record above.") using the `text_muted` color.

### 4.4 Edge Cases & UI Polish
- **Dynamic Asset Paths:** Always use a helper to load assets, ensuring compatibility between the script execution context and the temporary folders created by the PyInstaller executable (`sys._MEIPASS`).
  ```python
  def get_asset_path(relative_path: str) -> str:
      if hasattr(sys, '_MEIPASS'):
          return os.path.join(sys._MEIPASS, relative_path)
      return os.path.join(os.path.dirname(os.path.abspath(__file__)), relative_path)
  ```
- **Modal Dialogs (`CTkToplevel`):** Must call `.grab_set()`, `.lift()`, and `.focus_force()` immediately after instantiation to ensure focus trapping and placement above the main frame.
- **Cascade Deletions:** Prevent deleting a class containing enrolled students. Show a validation warning: *"Cannot delete class — X students are enrolled."*
- **Attendance Duplication:** Guard database inserts with `UNIQUE(person_id, person_type, date)` constraints. Pre-populate existing records if reloading an already-marked date.
- **Idempotency:** Fee generation and daily queries must use idempotent statements like `INSERT OR IGNORE`.
- **Performance:** For larger datasets, implement pagination (e.g., 50 rows per page) in table displays. Always debounce text searches (delay query execution by 300ms using CustomTkinter's `after()` handler).

---

## 5. Development & Build Phases

Implement and test modules strictly following the dependency roadmap:

1. **Phase 1: Foundation:** Directories, `requirements.txt`, `database/db.py` (initialize tables), helpers, and validators.
2. **Phase 2: App Shell:** Dialogs, tables, login, and sidebar template.
3. **Phase 3: Core Data:** Class, Student, Teacher, and Staff frames.
4. **Phase 4: Operations:** Attendance, Exams/Marks, and Fees modules.
5. **Phase 5: Reports & Dashboard:** Matplotlib metrics dashboard, ReportLab PDF generators, and Excel exports.
6. **Phase 6: Settings & Polish:** Backup/restore, toast system, keyboard shortcuts (Ctrl+F, Esc), and spacing adjustments.
7. **Phase 7: Packaging:** PyInstaller standalone compilation and cross-environment verification.
