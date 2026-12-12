
import sqlite3
from pathlib import Path

# Database configuration
BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "database"
DB_PATH = DB_DIR / "job_applications.db"


def get_connection():
    DB_DIR.mkdir(exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                location TEXT,
                job_type TEXT,
                salary TEXT,
                application_date TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Applied',
                job_link TEXT,
                notes TEXT,
                follow_up_date TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


def add_application(
    company, role, location, job_type, salary,
    application_date, status, job_link, notes, follow_up_date
):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO applications (
                company, role, location, job_type, salary,
                application_date, status, job_link, notes, follow_up_date
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            company, role, location, job_type, salary,
            application_date, status, job_link, notes, follow_up_date
        ))
        conn.commit()


def get_applications():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT * FROM applications
            ORDER BY application_date DESC, id DESC
        """).fetchall()

    return [dict(row) for row in rows]


def update_application_status(application_id, status):
    with get_connection() as conn:
        conn.execute("""
            UPDATE applications
            SET status = ?
            WHERE id = ?
        """, (status, application_id))
        conn.commit()


def edit_application(
    application_id, company, role, location, job_type,
    salary, application_date, status, job_link, notes, follow_up_date
):
    with get_connection() as conn:
        conn.execute("""
            UPDATE applications
            SET company = ?, role = ?, location = ?,
                job_type = ?, salary = ?, application_date = ?,
                status = ?, job_link = ?, notes = ?, follow_up_date = ?
            WHERE id = ?
        """, (
            company, role, location, job_type, salary,
            application_date, status, job_link, notes,
            follow_up_date, application_id
        ))
        conn.commit()


def delete_application(application_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM applications WHERE id = ?",
            (application_id,)
        )
        conn.commit()
