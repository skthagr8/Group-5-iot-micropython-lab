import sqlite3

conn = sqlite3.connect("sensor.db")

cursor = conn.cursor()

for row in cursor.execute(
"SELECT * FROM readings"):
    print(row)