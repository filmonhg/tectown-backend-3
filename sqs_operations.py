import sqlite3

# 1. Connect to a local SQLite database (this creates 'school.db' automatically)
connection = sqlite3.connect("school.db")
cursor = connection.cursor()

# Create tables for demonstration
cursor.execute(
    "CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)"
)
cursor.execute(
    "CREATE TABLE IF NOT EXISTS enrollments (enrollment_id INTEGER PRIMARY KEY, student_id INTEGER, course_name TEXT)"
)

# Clear any previous data for a fresh run
cursor.execute("DELETE FROM students")
cursor.execute("DELETE FROM enrollments")


# ==========================================
# 2. INSERT: Adding new records into the table
# ==========================================
print("--- INSERT OPERATIONS ---")
cursor.execute("INSERT INTO students (name, age) VALUES ('Alice', 22)")
cursor.execute("INSERT INTO students (name, age) VALUES ('Bob', 24)")
cursor.execute("INSERT INTO students (name, age) VALUES ('Charlie', 21)")

# Inserting course enrollments linked to student IDs
cursor.execute(
    "INSERT INTO enrollments (student_id, course_name) VALUES (1, 'Python Programming')"
)
cursor.execute(
    "INSERT INTO enrollments (student_id, course_name) VALUES (1, 'Database Design')"
)
cursor.execute(
    "INSERT INTO enrollments (student_id, course_name) VALUES (2, 'Web Development')"
)
# Note: Charlie (id=3) has no course enrollment to demonstrate JOINS later.

connection.commit()
print("Records inserted successfully.\n")


# ==========================================
# 3. SELECT: Querying and reading data
# ==========================================
print("--- SELECT OPERATION ---")
cursor.execute("SELECT id, name, age FROM students")
students = cursor.fetchall()

print("All Students:")
for row in students:
    print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]}")
print()


# ==========================================
# 4. UPDATE: Modifying existing records
# ==========================================
print("--- UPDATE OPERATION ---")
print("Updating Bob's age from 24 to 25...")
cursor.execute("UPDATE students SET age = 25 WHERE name = 'Bob'")
connection.commit()

# Verify the update
cursor.execute("SELECT name, age FROM students WHERE name = 'Bob'")
print("Updated Record:", cursor.fetchone())
print()


# ==========================================
# 5. JOIN: Combining data from two tables
# ==========================================
print("--- JOIN OPERATION (INNER JOIN) ---")
# Matches students with their respective course enrollments using student_id
query = """
    SELECT students.name, enrollments.course_name 
    FROM students 
    INNER JOIN enrollments ON students.id = enrollments.student_id
"""
cursor.execute(query)
results = cursor.fetchall()

print("Student Courses (Inner Join results):")
for row in results:
    print(f"Student: {row[0]} enrolled in {row[1]}")
print()


# ==========================================
# 6. DELETE: Removing records from a table
# ==========================================
print("--- DELETE OPERATION ---")
print("Deleting Charlie from the database...")
cursor.execute("DELETE FROM students WHERE name = 'Charlie'")
connection.commit()

# Verify deletion
cursor.execute("SELECT id, name FROM students")
print("Remaining Students:", cursor.fetchall())

# Close the database connection safely
connection.close()