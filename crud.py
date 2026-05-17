import psycopg2

# --- Configuration ---
# !! IMPORTANT: Change 'yourpassword' to your actual PostgreSQL password !!
DB_CONFIG = {
    "dbname": "school",
    "user": "postgres",
    "password": "az@1234",
    "host": "localhost",
    "port": "5432"
}

# --- Core Functions ---

def create_table():
    """Creates the students table if it doesn't exist."""
    try:
        # 'with' statements automatically close the connection/commit changes
        with psycopg2.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS students (
                        id SERIAL PRIMARY KEY,
                        name VARCHAR(100),
                        age INT,
                        course VARCHAR(100)
                    );
                """)
        print("Table created safely!")
    except Exception as e:
        print(f"Error creating table: {e}")

def insert_student(name, age, course):
    """Adds a new student."""
    try:
        with psycopg2.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cur:
                # Using %s prevents SQL injection attacks
                cur.execute(
                    "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)",
                    (name, age, course)
                )
        print(f"Student {name} added.")
    except Exception as e:
        print(f"Error inserting student: {e}")

def fetch_all_students():
    """Retrieves and prints all students."""
    try:
        with psycopg2.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM students")
                rows = cur.fetchall()
                if rows:
                    for row in rows:
                        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}")
                else:
                    print("No students found.")
    except Exception as e:
        print(f"Error fetching data: {e}")

def update_student_age(name, new_age):
    """Updates a student's age."""
    try:
        with psycopg2.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "UPDATE students SET age = %s WHERE name = %s",
                    (new_age, name)
                )
        print(f"Updated age for {name}.")
    except Exception as e:
        print(f"Error updating data: {e}")

def delete_student(name):
    """Deletes a student by name."""
    try:
        with psycopg2.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "DELETE FROM students WHERE name = %s",
                    (name,)
                )
        print(f"Deleted student {name}.")
    except Exception as e:
        print(f"Error deleting data: {e}")

# --- Mini Project: CLI App (Student Manager) ---
def run_cli_app():
    """Simple command-line interface for managing students."""
    create_table() # Ensure table exists before starting the app
    while True:
        print("\n--- Student Manager ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Age")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter name: ")
            age = int(input("Enter age: "))
            course = input("Enter course: ")
            insert_student(name, age, course)
        elif choice == "2":
            fetch_all_students()
        elif choice == "3":
            name = input("Enter name of student to update: ")
            new_age = int(input("Enter new age: "))
            update_student_age(name, new_age)
        elif choice == "4":
            name = input("Enter name of student to delete: ")
            delete_student(name)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

# --- Run the App ---
if __name__ == "__main__":
    run_cli_app()