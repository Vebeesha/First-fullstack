import sqlite3

# Connect to database
connection = sqlite3.connect("students.db")

# Create cursor
cursor = connection.cursor()

# Create student table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students
        student_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        marks INTEGER
    )
""")

# Insert student records
cursor.execute("""
    INSERT OR IGNORE INTO students
    (student_id, name, marks)
    VALUES
    (101, 'Sarah', 100),
    (102, 'John', 85),
    (103, 'Priya', 92)
""")

# Save changes
connection.commit()

# Close connection
connection.close()

print("Database created successfully!")