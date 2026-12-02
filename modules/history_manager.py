
import sqlite3
from datetime import datetime
from pathlib import Path


# Database path
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "history.db"


def get_connection():
    """Create and return SQLite database connection."""
    return sqlite3.connect(DB_PATH)


def initialize_database():
    """Create analysis history table if it does not exist."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_name TEXT NOT NULL,
            job_role TEXT NOT NULL,
            match_score REAL,
            quality_score REAL,
            analysis_date TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(resume_name, job_role, match_score, quality_score):
    """Save one resume analysis record."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO analysis_history (
            resume_name,
            job_role,
            match_score,
            quality_score,
            analysis_date
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        resume_name,
        job_role,
        match_score,
        quality_score,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_all_history():
    """Retrieve all analysis records."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            resume_name,
            job_role,
            match_score,
            quality_score,
            analysis_date
        FROM analysis_history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    connection.close()

    return records


def get_analysis_by_id(record_id):
    """Retrieve a particular analysis record."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM analysis_history
        WHERE id = ?
    """, (record_id,))

    record = cursor.fetchone()
    connection.close()

    return record


def delete_analysis(record_id):
    """Delete a particular history record."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM analysis_history
        WHERE id = ?
    """, (record_id,))

    connection.commit()
    deleted_count = cursor.rowcount
    connection.close()

    return deleted_count > 0


def clear_all_history():
    """Delete all analysis history records."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM analysis_history")

    connection.commit()
    connection.close()
