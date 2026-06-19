import sqlite3

conn = sqlite3.connect("queries.db")

cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM query_logs")
total_queries = cursor.fetchone()[0]

print("Total Queries:", total_queries)

cursor.execute("""
SELECT question, timestamp
FROM query_logs
ORDER BY id DESC
LIMIT 1
""")

latest = cursor.fetchone()

print("\nLatest Question:")
print(latest[0])

print("\nTimestamp:")
print(latest[1])

conn.close()