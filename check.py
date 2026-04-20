import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("SELECT id, username FROM users")
rows = cursor.fetchall()

for r in rows:
    print(r)

conn.close()