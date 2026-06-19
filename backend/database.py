import sqlite3

conn = sqlite3.connect("queries.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS query_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    answer TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

print("Database Created Successfully")

conn.close()
def save_query(question, answer):
    conn = sqlite3.connect("queries.db")

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO query_logs (question, answer)
    VALUES (?, ?)
    """, (question, answer))

    conn.commit()
    conn.close()