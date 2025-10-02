🎓 Student Management System (Python + SQLite)

A command-line Student Management System built with Python, SQLite, and enhanced with Colorama for colored outputs and PrettyTable for displaying tabular data.

This system allows you to manage students and courses with full CRUD operations, search functionality, and course-student linking.

🚀 Features

✅ Students Table (CRUD)

Add new students with Name, Age, and Course

View all students in a formatted table

Update existing student details

Delete students by ID

Find students above 20 years old

Search students by specific column or across all columns

Add new custom columns dynamically



✅ Courses Table (CRUD)

Create a dedicated COURSES table

Add new courses

View available courses

Delete courses by ID

Link a student to a specific course



✅ User-Friendly CLI

Colored text prompts and messages

Tabular data display with PrettyTable

Error handling with clear messages



🛠️ Technologies Used

Python 3.x

SQLite3 (built-in Python database)

Colorama (colored text output)

PrettyTable (beautiful table display)



📦 Installation

Clone this repository:

git clone https://github.com/Laju-okoro/mini-student-management-system.git
cd mini-student-management-system



Install dependencies:

pip install colorama prettytable


Run the application:

python students_db.py

📖 Usage

Once you run the script, you will see the main menu:

========= STUDENT MANAGEMENT SYSTEM =========
1. ADD STUDENTS
2. VIEW STUDENTS
3. UPDATE STUDENTS
4. DELETE STUDENTS
5. FIND STUDENTS ABOVE 20 YEARS OLD
6. CREATE COURSES TABLE
7. ADD COURSE
8. VIEW COURSES
9. LINK STUDENT TO COURSE
10. ADD NEW COLUMN TO STUDENT TABLE
11. SEARCH STUDENTS (SINGLE OR MULTIPLE COLUMNS)
12. DELETE COURSE
13. EXIT


👉 Simply enter the option number to perform the desired action.

🧑‍💻 Example Workflows
Add a Student
ENTER STUDENT NAME: JOHN DOE
ENTER STUDENT AGE: 21
ENTER STUDENT COURSE: COMPUTER SCIENCE
✅ STUDENT JOHN DOE ADDED.

View Students
📋 STUDENT RECORDS:
+----+----------+-----+----------------+
| ID |   NAME   | AGE |     COURSE     |
+----+----------+-----+----------------+
|  1 | JOHN DOE |  21 | COMPUTER SCIENCE |
+----+----------+-----+----------------+


Link Student to Course
ENTER STUDENT ID: 1
ENTER COURSE ID: 2
🔗 STUDENT 1 LINKED TO COURSE "MATHEMATICS".



📂 Project Structure
student-management-system/
│-- students_db.py    # Main application file
│-- students.db       # SQLite database (auto-created on first run)
│-- README.md         # Project documentation



✅ Future Improvements

Add authentication system (Admin login)

Export student records to CSV/Excel

Add GPA or Grades management

Build a GUI version using Tkinter or PyQt



🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.