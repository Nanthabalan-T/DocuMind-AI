import sqlite3

conn = sqlite3.connect("queries.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM query_logs")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()