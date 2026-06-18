import sqlite3

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Expenses Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    description TEXT,
    paid_by TEXT,
    expense_date TEXT
)
""")

# Contributions Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS contributions(
    contribution_id INTEGER PRIMARY KEY AUTOINCREMENT,
    expense_id INTEGER,
    contributor_name TEXT,
    amount REAL
)
""")

conn.commit()
conn.close()

print("Database Created Successfully!")