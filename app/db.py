import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'forensics.db')

def get_sqlite_connection():
    try:
        conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        conn.row_factory = sqlite3.Row  # Enable dictionary-like access
        return conn
    except Exception as e:
        print(f"Error connecting to SQLite: {e}")
        return None

mydb = get_sqlite_connection()
if mydb:
    print("SQLite database connection successful")