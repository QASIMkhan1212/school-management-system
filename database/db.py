import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "school.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def initialize_database():
    print(f"Initializing database at: {DB_PATH}")
    conn = get_connection()
    cursor = conn.cursor()

    schema_sql = """
    -- Users (for login)
    CREATE TABLE IF NOT EXISTS users (
        id            INTEGER PRIMARY KEY AUTOINCREMENT,
        username      TEXT    NOT NULL UNIQUE,
        password_hash TEXT    NOT NULL,
        role          TEXT    NOT NULL DEFAULT 'teacher',
        full_name     TEXT,
        created_at    TEXT    DEFAULT (datetime('now', 'localtime')),
        is_active     INTEGER DEFAULT 1
    );

    -- Classes
    CREATE TABLE IF NOT EXISTS classes (
        id         INTEGER PRIMARY KEY AUTOINCREMENT,
        name       TEXT    NOT NULL,
        section    TEXT    NOT NULL DEFAULT 'A',
        UNIQUE(name, section)
    );

    -- Subjects
    CREATE TABLE IF NOT EXISTS subjects (
        id       INTEGER PRIMARY KEY AUTOINCREMENT,
        name     TEXT    NOT NULL,
        code     TEXT,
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
        dob          TEXT,
        gender       TEXT,
        address      TEXT,
        parent_name  TEXT,
        parent_phone TEXT,
        student_phone TEXT,
        email        TEXT,
        photo_path   TEXT,
        admission_date TEXT DEFAULT (date('now', 'localtime')),
        status       TEXT DEFAULT 'active',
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
        specialization TEXT,
        address       TEXT,
        join_date     TEXT,
        salary        REAL    DEFAULT 0.0,
        photo_path    TEXT,
        status        TEXT    DEFAULT 'active',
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
        role        TEXT    NOT NULL,
        email       TEXT,
        phone       TEXT,
        address     TEXT,
        join_date   TEXT,
        salary      REAL    DEFAULT 0.0,
        photo_path  TEXT,
        status        TEXT    DEFAULT 'active',
        created_at  TEXT    DEFAULT (datetime('now', 'localtime'))
    );

    -- Attendance
    CREATE TABLE IF NOT EXISTS attendance (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        person_id   INTEGER NOT NULL,
        person_type TEXT    NOT NULL,
        date        TEXT    NOT NULL,
        status      TEXT    NOT NULL,
        notes       TEXT,
        marked_by   INTEGER,
        created_at  TEXT    DEFAULT (datetime('now', 'localtime')),
        UNIQUE(person_id, person_type, date)
    );

    -- Exams
    CREATE TABLE IF NOT EXISTS exams (
        id         INTEGER PRIMARY KEY AUTOINCREMENT,
        name       TEXT    NOT NULL,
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
        fee_type    TEXT    NOT NULL,
        amount      REAL    NOT NULL,
        due_day     INTEGER DEFAULT 10,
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
        month_year   TEXT    NOT NULL,
        paid_date    TEXT,
        payment_mode TEXT    DEFAULT 'cash',
        receipt_no   TEXT    UNIQUE,
        status       TEXT    DEFAULT 'pending',
        notes        TEXT,
        collected_by INTEGER,
        created_at   TEXT    DEFAULT (datetime('now', 'localtime')),
        FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
    );

    -- Settings
    CREATE TABLE IF NOT EXISTS settings (
        key   TEXT PRIMARY KEY,
        value TEXT
    );
    """
    cursor.executescript(schema_sql)

    # Indexes
    index_sql = """
    CREATE INDEX IF NOT EXISTS idx_students_class    ON students(class_id);
    CREATE INDEX IF NOT EXISTS idx_attendance_date   ON attendance(date);
    CREATE INDEX IF NOT EXISTS idx_attendance_person ON attendance(person_id, person_type);
    CREATE INDEX IF NOT EXISTS idx_marks_student     ON marks(student_id);
    CREATE INDEX IF NOT EXISTS idx_marks_exam        ON marks(exam_id);
    CREATE INDEX IF NOT EXISTS idx_fees_student      ON fee_payments(student_id);
    CREATE INDEX IF NOT EXISTS idx_fees_month        ON fee_payments(month_year);
    """
    cursor.executescript(index_sql)

    seed_sql = """
    INSERT OR IGNORE INTO users (username, password_hash, role, full_name)
    VALUES ('admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', 'admin', 'Administrator');


    INSERT OR IGNORE INTO settings (key, value) VALUES
        ('school_name',     'Bright Future School'),
        ('school_address',  '123 Education Street, City'),
        ('school_phone',    '+92-000-0000000'),
        ('school_email',    'info@school.com'),
        ('current_session', '2024-2025'),
        ('currency_symbol', 'Rs.'),
        ('date_format',     '%d-%m-%Y'),
        ('attendance_mode', 'daily');
    """
    cursor.executescript(seed_sql)

    conn.commit()
    conn.close()


# Users
def get_user_by_username(username: str) -> dict | None:
    conn = get_connection()
    user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    conn.close()
    return dict(user) if user else None

# Classes
def add_class(name: str, section: str) -> int:
    conn = get_connection()
    cursor = conn.execute("INSERT INTO classes (name, section) VALUES (?, ?)", (name, section))
    conn.commit()
    class_id = cursor.lastrowid
    conn.close()
    return class_id

def get_all_classes() -> list[dict]:
    conn = get_connection()
    classes = conn.execute("SELECT * FROM classes").fetchall()
    conn.close()
    return [dict(c) for c in classes]

def delete_class(class_id: int) -> None:
    conn = get_connection()
    conn.execute("DELETE FROM classes WHERE id = ?", (class_id,))
    conn.commit()
    conn.close()

# Subjects
def add_subject(name, code, class_id) -> int:
    conn = get_connection()
    cursor = conn.execute("INSERT INTO subjects (name, code, class_id) VALUES (?, ?, ?)", (name, code, class_id))
    conn.commit()
    sub_id = cursor.lastrowid
    conn.close()
    return sub_id

def get_subjects_by_class(class_id: int) -> list[dict]:
    conn = get_connection()
    subjects = conn.execute("SELECT * FROM subjects WHERE class_id = ?", (class_id,)).fetchall()
    conn.close()
    return [dict(s) for s in subjects]

def delete_subject(subject_id: int) -> None:
    conn = get_connection()
    conn.execute("DELETE FROM subjects WHERE id = ?", (subject_id,))
    conn.commit()
    conn.close()

# Students
def add_student(name, roll_no, class_id, dob, gender, address,
                parent_name, parent_phone, student_phone, email, photo_path) -> int:
    conn = get_connection()
    cursor = conn.execute("""INSERT INTO students (name, roll_no, class_id, dob, gender, address, parent_name, parent_phone, student_phone, email, photo_path)
                             VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", 
                             (name, roll_no, class_id, dob, gender, address, parent_name, parent_phone, student_phone, email, photo_path))
    conn.commit()
    s_id = cursor.lastrowid
    conn.close()
    return s_id

def get_all_students(status='active') -> list[dict]:
    conn = get_connection()
    students = conn.execute("SELECT * FROM students WHERE status = ?", (status,)).fetchall()
    conn.close()
    return [dict(s) for s in students]

def get_student_by_id(student_id: int) -> dict | None:
    conn = get_connection()
    student = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    conn.close()
    return dict(student) if student else None

def delete_student(student_id: int) -> None:
    conn = get_connection()
    conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()

def search_students(query: str) -> list[dict]:
    conn = get_connection()
    query_str = f"%{query}%"
    students = conn.execute("SELECT * FROM students WHERE (name LIKE ? OR roll_no LIKE ?) AND status = 'active'", 
                            (query_str, query_str)).fetchall()
    conn.close()
    return [dict(s) for s in students]

# Teachers
def add_teacher(name, employee_id, email, phone, qualification,
                specialization, address, join_date, salary, photo_path) -> int:
    conn = get_connection()
    cursor = conn.execute("""INSERT INTO teachers (name, employee_id, email, phone, qualification, specialization, address, join_date, salary, photo_path)
                             VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", 
                             (name, employee_id, email, phone, qualification, specialization, address, join_date, salary, photo_path))
    conn.commit()
    t_id = cursor.lastrowid
    conn.close()
    return t_id

def get_all_teachers(status='active') -> list[dict]:
    conn = get_connection()
    teachers = conn.execute("SELECT * FROM teachers WHERE status = ?", (status,)).fetchall()
    conn.close()
    return [dict(t) for t in teachers]

def delete_teacher(teacher_id: int) -> None:
    conn = get_connection()
    conn.execute("DELETE FROM teachers WHERE id = ?", (teacher_id,))
    conn.commit()
    conn.close()

# Staff
def add_staff(name, employee_id, role, email, phone, address,
              join_date, salary, photo_path) -> int:
    conn = get_connection()
    cursor = conn.execute("""INSERT INTO staff (name, employee_id, role, email, phone, address, join_date, salary, photo_path)
                             VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""", 
                             (name, employee_id, role, email, phone, address, join_date, salary, photo_path))
    conn.commit()
    s_id = cursor.lastrowid
    conn.close()
    return s_id

def get_all_staff(status='active') -> list[dict]:
    conn = get_connection()
    staff = conn.execute("SELECT * FROM staff WHERE status = ?", (status,)).fetchall()
    conn.close()
    return [dict(s) for s in staff]


# Attendance
def mark_attendance(person_id, person_type, date, status, notes='', marked_by=None) -> None:
    conn = get_connection()
    conn.execute("""INSERT OR REPLACE INTO attendance (person_id, person_type, date, status, notes, marked_by)
                    VALUES (?, ?, ?, ?, ?, ?)""", (person_id, person_type, date, status, notes, marked_by))
    conn.commit()
    conn.close()

def get_attendance(person_id, person_type, date) -> dict | None:
    conn = get_connection()
    row = conn.execute("SELECT * FROM attendance WHERE person_id = ? AND person_type = ? AND date = ?", 
                       (person_id, person_type, date)).fetchone()
    conn.close()
    return dict(row) if row else None

def get_class_attendance(class_id, date) -> list[dict]:
    conn = get_connection()
    rows = conn.execute("""SELECT s.id, s.name, s.roll_no, a.status, a.notes 
                           FROM students s 
                           LEFT JOIN attendance a ON s.id = a.person_id AND a.person_type = 'student' AND a.date = ?
                           WHERE s.class_id = ?""", (date, class_id)).fetchall()
    conn.close()
    return [dict(r) for r in rows]

def bulk_mark_attendance(class_id, date, attendance_dict, marked_by=None) -> None:
    conn = get_connection()
    for student_id, status in attendance_dict.items():
        conn.execute("""INSERT OR REPLACE INTO attendance (person_id, person_type, date, status, marked_by)
                        VALUES (?, 'student', ?, ?, ?)""", (student_id, date, status, marked_by))
    conn.commit()
    conn.close()

# Exams & Marks
def add_exam(name, class_id, exam_date, max_marks) -> int:
    conn = get_connection()
    cursor = conn.execute("INSERT INTO exams (name, class_id, exam_date, max_marks) VALUES (?, ?, ?, ?)", 
                          (name, class_id, exam_date, max_marks))
    conn.commit()
    exam_id = cursor.lastrowid
    conn.close()
    return exam_id

def save_marks(student_id, exam_id, subject_id, marks, max_marks) -> None:
    conn = get_connection()
    conn.execute("""INSERT OR REPLACE INTO marks (student_id, exam_id, subject_id, marks, max_marks)
                    VALUES (?, ?, ?, ?, ?)""", (student_id, exam_id, subject_id, marks, max_marks))
    conn.commit()
    conn.close()

def get_class_fees(class_id, month_year) -> list[dict]:
    conn = get_connection()
    rows = conn.execute("""SELECT fp.*, s.name as student_name, s.roll_no 
                           FROM fee_payments fp
                           JOIN students s ON fp.student_id = s.id
                           WHERE s.class_id = ? AND fp.month_year = ?""", 
                           (class_id, month_year)).fetchall()
    conn.close()
    return [dict(r) for r in rows]

def calculate_grade(percentage: float) -> str:
    if percentage >= 90: return 'A+'
    if percentage >= 80: return 'A'
    if percentage >= 70: return 'B'
    if percentage >= 60: return 'C'
    if percentage >= 50: return 'D'
    return 'F'

# Fees
def add_fee_structure(class_id, fee_type, amount, due_day) -> int:
    conn = get_connection()
    cursor = conn.execute("INSERT INTO fee_structure (class_id, fee_type, amount, due_day) VALUES (?, ?, ?, ?)",
                          (class_id, fee_type, amount, due_day))
    conn.commit()
    fee_id = cursor.lastrowid
    conn.close()
    return fee_id

def create_fee_record(student_id, fee_type, amount_due, month_year) -> int:
    conn = get_connection()
    # Unique constraint prevents duplicate fee records for same month/type
    cursor = conn.execute("""INSERT OR IGNORE INTO fee_payments (student_id, fee_type, amount_due, month_year)
                             VALUES (?, ?, ?, ?)""", (student_id, fee_type, amount_due, month_year))
    conn.commit()
    payment_id = cursor.lastrowid
    conn.close()
    return payment_id

def record_fee_payment(payment_id, amount_paid, paid_date, payment_mode, receipt_no, collected_by) -> None:
    conn = get_connection()
    conn.execute("""UPDATE fee_payments SET amount_paid = ?, paid_date = ?, payment_mode = ?, 
                    receipt_no = ?, collected_by = ?, status = 'paid' WHERE id = ?""",
                 (amount_paid, paid_date, payment_mode, receipt_no, collected_by, payment_id))
    conn.commit()
    conn.close()

def generate_receipt_no() -> str:
    import uuid
    return f"RCP-{uuid.uuid4().hex[:8].upper()}"

def generate_monthly_fees(month_year: str) -> None:
    conn = get_connection()
    students = conn.execute("SELECT id, class_id FROM students WHERE status = 'active'").fetchall()
    for s in students:
        fees = conn.execute("SELECT fee_type, amount FROM fee_structure WHERE class_id = ?", (s['class_id'],)).fetchall()
        for f in fees:
            conn.execute("""INSERT OR IGNORE INTO fee_payments (student_id, fee_type, amount_due, month_year)
                            VALUES (?, ?, ?, ?)""", (s['id'], f['fee_type'], f['amount'], month_year))
    conn.commit()
    conn.close()

# Settings
def get_setting(key: str) -> str:
    conn = get_connection()
    row = conn.execute("SELECT value FROM settings WHERE key = ?", (key,)).fetchone()
    conn.close()
    return row['value'] if row else ""

def set_setting(key: str, value: str) -> None:
    conn = get_connection()
    conn.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (key, value))
    conn.commit()
    conn.close()

def get_all_settings() -> dict:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM settings").fetchall()
    conn.close()
    return {row['key']: row['value'] for row in rows}

# Dashboard Stats
def get_dashboard_stats() -> dict:
    conn = get_connection()
    
    total_students = conn.execute("SELECT COUNT(*) FROM students WHERE status = 'active'").fetchone()[0]
    total_teachers = conn.execute("SELECT COUNT(*) FROM teachers WHERE status = 'active'").fetchone()[0]
    total_staff = conn.execute("SELECT COUNT(*) FROM staff WHERE status = 'active'").fetchone()[0]
    
    today = __import__('datetime').date.today().isoformat()
    attendance = conn.execute("SELECT status, COUNT(*) FROM attendance WHERE date = ? AND person_type = 'student' GROUP BY status", (today,)).fetchall()
    
    attend_dict = {'present': 0, 'absent': 0, 'leave': 0}
    for row in attendance:
        attend_dict[row[0]] = row[1]
    
    total_attend = sum(attend_dict.values())
    attend_dict['percentage'] = (attend_dict['present'] / total_attend * 100) if total_attend > 0 else 0
    
    teacher_attend = conn.execute("SELECT status, COUNT(*) FROM attendance WHERE date = ? AND person_type = 'teacher' GROUP BY status", (today,)).fetchall()
    teach_attend_dict = {'present': 0, 'absent': 0}
    for row in teacher_attend:
        if row[0] in teach_attend_dict: teach_attend_dict[row[0]] = row[1]
        
    current_month = __import__('datetime').date.today().strftime('%Y-%m')
    fees = conn.execute("SELECT SUM(amount_due), SUM(amount_paid) FROM fee_payments WHERE month_year = ?", (current_month,)).fetchone()
    fee_summary = {'collected': fees[1] or 0, 'pending': (fees[0] or 0) - (fees[1] or 0)}
    
    recent = conn.execute("SELECT name, admission_date FROM students ORDER BY created_at DESC LIMIT 5").fetchall()
    recent_admissions = [dict(r) for r in recent]
    
    conn.close()
    return {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_staff': total_staff,
        'today_student_attendance': attend_dict,
        'today_teacher_attendance': teach_attend_dict,
        'monthly_fee_collection': fee_summary,
        'recent_admissions': recent_admissions,
    }

def get_monthly_attendance_chart_data(year: int) -> dict:
    conn = get_connection()
    months = []
    percentages = []
    for m in range(1, 13):
        month_str = f"{year}-{m:02d}"
        data = conn.execute("""SELECT 
            SUM(CASE WHEN status = 'present' THEN 1 ELSE 0 END) as present,
            COUNT(*) as total
            FROM attendance WHERE date LIKE ? AND person_type = 'student'""", (f"{month_str}%",)).fetchone()
        
        months.append(month_str)
        if data and data['total'] > 0:
            percentages.append((data['present'] / data['total']) * 100)
        else:
            percentages.append(0)
            
    conn.close()
    return {'months': months, 'percentages': percentages}

def get_class_wise_student_count() -> list[dict]:
    conn = get_connection()
    # Join classes and students, count students per class
    rows = conn.execute("""SELECT c.name || ' - ' || c.section as class_name, COUNT(s.id) as count
                           FROM classes c
                           LEFT JOIN students s ON c.id = s.class_id AND s.status = 'active'
                           GROUP BY c.id""").fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_all_subjects() -> list[dict]:
    conn = get_connection()
    subjects = conn.execute("SELECT * FROM subjects").fetchall()
    conn.close()
    return [dict(s) for s in subjects]

def get_class_by_id(class_id: int) -> dict | None:
    conn = get_connection()
    class_info = conn.execute("SELECT * FROM classes WHERE id = ?", (class_id,)).fetchone()
    conn.close()
    return dict(class_info) if class_info else None

def get_student_marks(student_id: int, exam_id: int) -> list[dict]:
    conn = get_connection()
    marks = conn.execute("SELECT * FROM marks WHERE student_id = ? AND exam_id = ?", (student_id, exam_id)).fetchall()
    conn.close()
    return [dict(m) for m in marks]

def get_student_result_summary(student_id: int, exam_id: int) -> dict:
    conn = get_connection()
    data = conn.execute("""SELECT SUM(marks) as total_marks, SUM(max_marks) as total_max 
                           FROM marks WHERE student_id = ? AND exam_id = ?""", (student_id, exam_id)).fetchone()
    
    total_marks = data['total_marks'] or 0
    total_max = data['total_max'] or 0
    percentage = (total_marks / total_max * 100) if total_max > 0 else 0
    
    conn.close()
    return {
        'total_marks': total_marks,
        'total_max': total_max,
        'percentage': percentage,
        'grade': calculate_grade(percentage)
    }
