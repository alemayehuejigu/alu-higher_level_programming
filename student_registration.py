
import mysql.connector
from mysql.connector import Error


# 1. CONNECT TO DATABASE

def connect_database():
    try:
        # Connect to MySQL server
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password=""
        )

        cursor = connection.cursor()

        # Create database if it does not exist
        cursor.execute("CREATE DATABASE IF NOT EXISTS alu_registration_db")

        cursor.close()
        connection.close()

        # Connect to our database
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="alu_registration_db"
        )

        print("Database connected successfully!")
        return connection

    except Error as e:
        print("Connection failed:", e)
        return None


# 2. CREATE STUDENTS TABLE

def create_table(connection):
    cursor = connection.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS students (
        student_id INT PRIMARY KEY,
        name VARCHAR(100),
        programme VARCHAR(100),
        email VARCHAR(100),
        age INT
    )
    """

    cursor.execute(query)
    connection.commit()
    cursor.close()

    print("Students table created!")


# 3. INSERT FIVE STUDENTS

def insert_students(connection):
    cursor = connection.cursor()

    students = [
        (1001, "Abebe Kebede", "Software Engineering", "abebe@gmail.com", 21),
        (1002, "Sara Ahmed", "Data Science", "sara@gmail.com", 22),
        (1003, "John Peter", "Software Engineering", "john@gmail.com", 20),
        (1004, "Mary James", "Business Management", "mary@gmail.com", 23),
        (1005, "Daniel Tesfaye", "Data Science", "daniel@gmail.com", 21)
    ]

    query = """
    INSERT IGNORE INTO students
    (student_id, name, programme, email, age)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.executemany(query, students)
    connection.commit()

    print(cursor.rowcount, "students inserted.")

    cursor.close()


# 4. DISPLAY ALL STUDENTS

def display_students(connection):
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\n===== ALL STUDENTS =====")

    if students:
        for student in students:
            print(student)
    else:
        print("No students found.")

    cursor.close()


# 5. SEARCH STUDENT BY ID

def search_student(connection):
    student_id = int(input("Enter student ID: "))

    cursor = connection.cursor()

    query = "SELECT * FROM students WHERE student_id = %s"

    cursor.execute(query, (student_id,))
    student = cursor.fetchone()

    if student:
        print("\nStudent found:", student)
    else:
        print("Student not found.")

    cursor.close()


# 6. UPDATE STUDENT PROGRAMME

def update_student(connection):
    student_id = int(input("Enter student ID: "))
    new_programme = input("Enter new programme: ")

    cursor = connection.cursor()

    query = """
    UPDATE students
    SET programme = %s
    WHERE student_id = %s
    """

    cursor.execute(query, (new_programme, student_id))
    connection.commit()

    if cursor.rowcount > 0:
        print("Programme updated successfully!")
    else:
        print("Student not found or programme unchanged.")

    cursor.close()


# 7. DELETE STUDENT

def delete_student(connection):
    student_id = int(input("Enter student ID to delete: "))

    cursor = connection.cursor()

    query = "DELETE FROM students WHERE student_id = %s"

    cursor.execute(query, (student_id,))
    connection.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found.")

    cursor.close()


# 8. REGISTER A NEW STUDENT

def register_student(connection):
    student_id = int(input("Enter student ID: "))
    name = input("Enter name: ")
    programme = input("Enter programme: ")
    email = input("Enter email: ")
    age = int(input("Enter age: "))

    cursor = connection.cursor()

    query = """
    INSERT INTO students
    (student_id, name, programme, email, age)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(query, (student_id, name, programme, email, age))
    connection.commit()

    print("Student registered successfully!")

    cursor.close()


# 9. MAIN MENU

def main():
    connection = connect_database()

    if connection is None:
        return

    try:
        create_table(connection)
        insert_students(connection)

        while True:
            print("\n===== ALU STUDENT REGISTRATION =====")
            print("1. Register a new student")
            print("2. Display all students")
            print("3. Search student by ID")
            print("4. Update student programme")
            print("5. Delete student")
            print("6. Display final student list")
            print("7. Exit")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    register_student(connection)

                elif choice == "2":
                    display_students(connection)

                elif choice == "3":
                    search_student(connection)

                elif choice == "4":
                    update_student(connection)

                elif choice == "5":
                    delete_student(connection)

                elif choice == "6":
                    print("\n===== FINAL STUDENT LIST =====")
                    display_students(connection)

                elif choice == "7":
                    print("Goodbye!")
                    break

                else:
                    print("Invalid choice. Try again.")

            except ValueError:
                print("Please enter a valid number.")

            except Error as e:
                print("Database error:", e)

    finally:
        connection.close()
        print("Database connection closed.")


# RUN PROGRAM

if __name__ == "__main__":
    main()
