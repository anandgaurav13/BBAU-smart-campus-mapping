import sqlite3

conn = sqlite3.connect('database.db')
cur = conn.cursor()

cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("admin", "123"))

conn.commit()
conn.close()

print("User added")