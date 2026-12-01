
import sqlite3
from pathlib import Path


# Get the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Database file location
DATABASE_PATH = BASE_DIR / "bloom_bliss.db"


def get_connection():
    try:
        connection = sqlite3.connect(DATABASE_PATH)
        connection.row_factory = sqlite3.Row
        return connection

    except sqlite3.Error as error:
        print("Database connection error:", error)
        return None
