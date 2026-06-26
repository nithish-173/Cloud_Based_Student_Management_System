import sqlite3

connection = sqlite3.connect('students.db')

cursor = connection.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

connection.commit()
connection.close()

print("Database Created Successfully")