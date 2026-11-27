
import sqlite3
from pathlib import Path
from datetime import datetime

# Database folder
DB_FOLDER = Path("database")
DB_FOLDER.mkdir(exist_ok=True)

# Database file location
DB_PATH = DB_FOLDER / "visualizations.db"


# Connect to database
def get_connection():
    return sqlite3.connect(DB_PATH)


# Create database table
def initialize_database():

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS visualization_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                chart_type TEXT NOT NULL,
                x_column TEXT NOT NULL,
                y_column TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()


# Save visualization details
def save_visualization(
    filename,
    chart_type,
    x_column,
    y_column
):

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO visualization_history
            (filename, chart_type, x_column, y_column, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            filename,
            chart_type,
            x_column,
            y_column,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        connection.commit()


# Retrieve visualization history
def get_history():

    with get_connection() as connection:

        return connection.execute("""
            SELECT id, filename, chart_type,
                   x_column, y_column, created_at
            FROM visualization_history
            ORDER BY id DESC
        """).fetchall()


# Delete visualization history
def clear_history():

    with get_connection() as connection:

        connection.execute(
            "DELETE FROM visualization_history"
        )

        connection.commit()
