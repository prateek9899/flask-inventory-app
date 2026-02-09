import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

conn = sqlite3.connect(DB_PATH)

conn.execute("""
ALTER TABLE inventory ADD COLUMN updated_at TEXT
""")

conn.commit()
conn.close()

print("updated_at column added successfully")
