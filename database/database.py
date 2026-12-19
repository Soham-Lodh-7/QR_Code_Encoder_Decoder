import sqlite3
import os


# Database location
DATABASE_PATH = os.path.join(
    "database",
    "qr_history.db"
)


def get_connection():
    """Create and return a connection to the SQLite database."""

    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    """Create the history table if it does not already exist."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            operation TEXT NOT NULL,
            data TEXT NOT NULL,
            error_correction TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def add_history(
    operation,
    data,
    error_correction=None
):
    """Add an operation to the history."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO history (
            operation,
            data,
            error_correction
        )
        VALUES (?, ?, ?)
    """, (
        operation,
        data,
        error_correction
    ))

    connection.commit()
    connection.close()


def get_history():
    """Return all history records."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            operation,
            data,
            error_correction,
            timestamp
        FROM history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records


def clear_history():
    """Delete all history records."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("DELETE FROM history")

    connection.commit()
    connection.close()