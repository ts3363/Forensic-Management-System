import sqlite3
import os

DB_PATH = 'forensics.db'

def init_db():
    if os.path.exists(DB_PATH):
        print(f"Database {DB_PATH} already exists.")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create users table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        city TEXT,
        email TEXT,
        contact TEXT,
        address TEXT
    )
    ''')

    # Create accesslogs table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS accesslogs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        USER TEXT NOT NULL,
        LOGGEDIN TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        LOGGEDOUT TIMESTAMP
    )
    ''')

    # Create cases table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS cases (
        CASE_ID INTEGER PRIMARY KEY,
        OFFICER_ID INTEGER,
        DATE TEXT,
        STATUS TEXT,
        ADDRESS TEXT
    )
    ''')

    # Create evidence table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS evidence (
        PHOTO_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        PHOTO BLOB,
        FINGERPRINT BLOB,
        LAB_ID INTEGER,
        CASE_ID INTEGER,
        PHOTO_DATE TEXT,
        PROCESSING_METHOD TEXT
    )
    ''')

    conn.commit()
    conn.close()
    print(f"Database {DB_PATH} initialized successfully.")

if __name__ == "__main__":
    init_db()
