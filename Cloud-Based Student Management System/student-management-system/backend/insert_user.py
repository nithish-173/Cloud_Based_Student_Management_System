import sqlite3

connection = sqlite3.connect('students.db')

cursor = connection.cursor()

cursor.execute("""
INSERT INTO users (username, password)
VALUES (?, ?)
""", ("admin", "1234"))

connection.commit()
connection.close()

print("User Inserted Successfully")