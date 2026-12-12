
import sqlite3

from config import DATABASE_PATH, DATABASE_DIR


def get_connection():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DATABASE_PATH)


def initialize_database():

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS detections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT,
                plant_condition TEXT,
                confidence REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_detection(filename, condition, confidence):

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO detections
            (filename, plant_condition, confidence)
            VALUES (?, ?, ?)
            """,
            (filename, condition, float(confidence))
        )


def get_all_detections():

    with get_connection() as connection:
        cursor = connection.execute("""
            SELECT id, filename, plant_condition, confidence, created_at
            FROM detections
            ORDER BY id DESC
        """)

        return cursor.fetchall()


def get_detection_count():

    with get_connection() as connection:
        result = connection.execute(
            "SELECT COUNT(*) FROM detections"
        ).fetchone()

        return result[0]
