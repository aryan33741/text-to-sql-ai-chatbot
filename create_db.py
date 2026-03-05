import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY,
    customer TEXT,
    product TEXT,
    amount INTEGER
)
""")

data = [
    (1, "Alice", "Laptop", 1200),
    (2, "Bob", "Phone", 800),
    (3, "Alice", "Keyboard", 150),
    (4, "Charlie", "Monitor", 300),
    (5, "Bob", "Mouse", 50)
]

cursor.executemany("INSERT INTO sales VALUES (?, ?, ?, ?)", data)

conn.commit()
conn.close()

print("Database created successfully")