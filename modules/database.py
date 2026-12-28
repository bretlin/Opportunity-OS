
import sqlite3
import os
from datetime import date

DB_PATH = "data/opportunity_os.db"


def create_database():

    os.makedirs("data", exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    cursor.execute("PRAGMA table_info(applications)")
    columns = [column[1] for column in cursor.fetchall()]

    if "application_url" not in columns:
        cursor.execute("""
            ALTER TABLE applications
            ADD COLUMN application_url TEXT DEFAULT ''
        """)

    if "application_date" not in columns:
        cursor.execute("""
            ALTER TABLE applications
            ADD COLUMN application_date TEXT DEFAULT ''
        """)

    if "follow_up_date" not in columns:
        cursor.execute("""
            ALTER TABLE applications
            ADD COLUMN follow_up_date TEXT DEFAULT ''
        """)

    connection.commit()
    connection.close()


# Add application with duplicate prevention

def add_application(
    company,
    role,
    status,
    application_url="",
    follow_up_date=""
):

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id FROM applications
        WHERE LOWER(TRIM(company)) = LOWER(TRIM(?))
        AND LOWER(TRIM(role)) = LOWER(TRIM(?))
        """,
        (company, role)
    )

    existing_application = cursor.fetchone()

    if existing_application:
        connection.close()
        return False

    application_date = date.today().isoformat()

    cursor.execute(
        """
        INSERT INTO applications
        (
            company,
            role,
            status,
            application_url,
            application_date,
            follow_up_date
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            company,
            role,
            status,
            application_url,
            application_date,
            follow_up_date
        )
    )

    connection.commit()
    connection.close()

    return True


def get_applications():

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT company, role, status
        FROM applications
    """)

    applications = cursor.fetchall()
    connection.close()

    return applications


def get_applications_with_urls():

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT company, role, status, application_url
        FROM applications
    """)

    applications = cursor.fetchall()
    connection.close()

    return applications


def get_applications_with_dates():

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT company, role, status, application_url, application_date
        FROM applications
    """)

    applications = cursor.fetchall()
    connection.close()

    return applications


def get_applications_with_followups():

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT company, role, status, application_url,
               application_date, follow_up_date
        FROM applications
    """)

    applications = cursor.fetchall()
    connection.close()

    return applications


def delete_application(company, role, status):

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM applications
        WHERE company = ? AND role = ? AND status = ?
        """,
        (company, role, status)
    )

    connection.commit()
    connection.close()


def update_application(old_company, old_role, old_status, new_status):

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE applications
        SET status = ?
        WHERE company = ? AND role = ? AND status = ?
        """,
        (new_status, old_company, old_role, old_status)
    )

    connection.commit()
    connection.close()
