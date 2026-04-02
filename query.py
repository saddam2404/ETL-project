import sqlite3

conn = sqlite3.connect("output/utility_data.db")
cursor = conn.cursor()

# show tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tables:", cursor.fetchall())

# sample query
cursor.execute("SELECT * FROM retail_data LIMIT 5;")
rows = cursor.fetchall()

print("\nSample Data:")
for row in rows:
    print(row)

conn.close()