import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

conn = sqlite3.connect(DB_PATH)

# DROP old table
conn.execute("DROP TABLE IF EXISTS inventory")

# CREATE new table with updated_at
conn.execute("""
CREATE TABLE inventory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    updated_at TEXT
)
""")

conn.commit()
conn.close()

print("Inventory table recreated correctly")
