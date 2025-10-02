import sqlite3
from colorama import Fore, init
from prettytable import PrettyTable

#initializing colorama
init(autoreset=True)

#connect to database ( creates file if it doesnt exist)
conn = sqlite3.connect('students.db')

# Creates a cursur object to run SQL commands
cursor = conn.cursor()

#create table
cursor.execute('''
CREATE TABLE IF NOT EXISTS STUDENTS(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    NAME TEXT NOT NULL,
    AGE INTEGER,
    COURSE TEXT NOT NULL
    )
    ''')

conn.commit() # save changes

##========================================== PERFORMING CRUD OPERATIONS ==========================================

## ====================================== C- CREATE (INSERT DATA)=======================



#===============================================================================================
# 1. ADDING A NEW COLUMN
#================================================================================================

def add_column_to_students():
    try:
        column_name = input(Fore.CYAN + 'ENTER NEW COLUMN NAME: ').upper()
        column_type = input(Fore.CYAN + 'ENTER DATA TYPE (TEXT, INTEGER, REAL, BLOB): ').upper()

        cursor.execute(f'ALTER TABLE STUDENTS ADD COLUMN {column_name} {column_type}')
        conn.commit()
        print(Fore.GREEN + f'✅ COLUMN {column_name} ({column_type}) ADDED TO STUDENTS TABLE.')
    except sqlite3.OperationalError:
        print(Fore.RED + f'⚠️ COLUMN {column_name} MAY ALEADY EXISTS OR IS INVALID.')
    except Exception as e:
        print(Fore.RED + f'ERROR: {e}')

#==========================================================================================================================
# 2. STUDENT FUNCTIONS
#===========================================================================================================================

def add_student():
    try:
        name = input(Fore.CYAN + 'ENTER STUDENT NAME: ').upper()
        age = int(input(Fore.CYAN + 'ENTER STUDENT AGE: '))
        course = input(Fore.CYAN + 'ENTER STUDENT COURSE: ').upper()

        cursor.execute("INSERT INTO STUDENTS (NAME, AGE, COURSE) VALUES (?, ?, ?)",
        (name, age, course))
        conn.commit()
        print(Fore.GREEN + f'✅ STUDENT {name} ADDED.\n')
    except ValueError:
        print(Fore.RED + "❌ AGE MUST BE A NUMBER.\n")
    except Exception as e:
        print(Fore.RED + f'⚠️ ERROR: {e}\n')


## ================================ R- Read(Retrieve Data) ======================================
def view_students():
    try:
        cursor.execute('PRAGMA table_info(STUDENTS)')
        columns = [col[1].upper() for col in cursor.fetchall()]

        cursor.execute('SELECT * FROM STUDENTS')
        rows = cursor.fetchall()

        if rows:
            table = PrettyTable()
            table.field_names = columns
            for row in rows:
                table.add_row(row)

            print(Fore.YELLOW + '\n📋 STUDENT RECORDS: ')
            print(Fore.CYAN + str(table))
                
        else:
            print(Fore.RED + '\n⚠️ NO STUDENTS FOUND.\n')
    except Exception as e:
        print(Fore.RED + f'⚠️ ERROR: {e}\n')

##================================== U- Update(Modify Data) ==============================================
def update_student():
    try:
        student_id = int(input(Fore.CYAN + 'ENTER STUDENT ID TO UPDATE: '))
        
        cursor.execute("SELECT * FROM STUDENTS WHERE ID=?", (student_id,))
        student = cursor.fetchone()

        if not student:
            print(Fore.RED + f"❌ STUDENT WITH ID {student_id} NOT FOUND.\n")
            return

        cursor.execute('PRAGMA table_info(STUDENTS)')
        columns = [col[1].upper() for col in cursor.fetchall() if col[1].upper() != 'ID']
        print(Fore.YELLOW + '\nAVAILABLE COLUMNS TO UPDATE: ')
        for col in columns:
            print(Fore.CYAN + f'- {col}')

        column = input(Fore.CYAN + 'ENTER COLUMN NAME TO UPDATE: ').upper()
        if column not in [c.upper() for c in columns]:
            print(Fore.RED + '❌ INVALID COLUMN NAME. ')
            return
        
        new_value = input(Fore.CYAN + 'ENTER NEW VALUE: ').upper()

        cursor.execute(f'UPDATE STUDENTS SET {column}=? WHERE ID=?', (new_value, student_id))
        conn.commit()
        print(Fore.GREEN + f'✏️ STUDENT WITH ID NUMBER {student_id} UPDATED.\n')

    except ValueError:
        print(Fore.RED + '❌ ID AND AGE MUST BE NUMBERS.\n')
    except Exception as e:
        print(Fore.RED + f'⚠️ ERROR: {e}\n') 


## ======================== D- DELETE(Remove Data)=============================
def delete_student():
    try:
        student_id = int(input(Fore.CYAN + 'ENTER STUDENT ID TO DELETE: '))
        cursor.execute('DELETE FROM STUDENTS WHERE ID=?', (student_id,))
        conn.commit()
        print(Fore.GREEN + f'🗑️ STUDENT WITH ID NUMBER {student_id} DELETED.\n')
    except ValueError:
        print(Fore.RED + '❌ ID MUST BE NUMBERS.\n')
    except Exception as e:
        print(Fore.RED + f'⚠️ ERROR: {e}\n') 


def find_students_above_20():
    try:
        cursor.execute('SELECT * FROM STUDENTS WHERE AGE > 20')
        rows = cursor.fetchall()
        if rows:
            table = PrettyTable()
            table.field_names = [col[1].upper() for col in cursor.execute('PRAGMA table_info(STUDENTS)')]
            for row in rows:
                table.add_row(row)

            print(Fore.YELLOW + '\n👩‍🎓 STUDENTS ABOVE 20 YEARS OLD: ')
            print(Fore.CYAN + str(table))
        else:
            print(Fore.RED + '\n⚠️ NO STUDENTS ABOVE 20 YEARS OLD: ')
    except Exception as e:
        print(Fore.RED + f'⚠️ ERROR: {e}\n') 


#==========================================================================================================================================
# 3. SEARCH FUNTION
#==========================================================================================================================================

def search_students():
    try:
        cursor.execute('PRAGMA table_info(STUDENTS)')
        columns = [col[1].upper() for col in cursor.fetchall() if col[1].upper() != 'ID']

        print(Fore.YELLOW + '\nAVAILABLE COLUMNS TO SEARCH BY: ')
        for col in columns:
            print(Fore.CYAN + f'-{col}')

        print(Fore.MAGENTA + '\n👉 ENTER "ALL" TO SEARCH ACROSS ALL COLUMNS.')

        column = input(Fore.CYAN + "ENTER COLUMN NAME TO SEARCH (or ALL): ").upper()
        value = input(Fore.CYAN + 'ENTER VALUE TO SEARCH: ').upper()

        if column == 'ALL':
            query = ' OR '.join([f'{col} LIKE ?' for col in columns])
            params = tuple([f'%{value}%'] * len(columns))
            cursor.execute(f'SELECT * FROM STUDENTS WHERE {query}', params)
        else:
            if column not in [c.upper() for c in columns]:
                print(Fore.RED + "❌ INVALID COLUMN NAME.")
                return
            cursor.execute(f'SELECT * FROM STUDENTS WHERE {column} LIKE ?', (f"%{value}%",))

        rows = cursor.fetchall()

        if rows:
            table = PrettyTable()
            table.field_names = [col[1] for col in cursor.execute('PRAGMA table_info(STUDENTS)')]
            for row in rows:
                table.add_row(row)

            print(Fore.GREEN + f'\n📋 SEARCH RESULTS FOR "{value}":')
            print(Fore.CYAN + str(table))
        else:
            print(Fore.RED + f'\n⚠️ NO STUDENTS FOUND MATCHING "{value}":')

    except Exception as e:
        print(Fore.RED + f'⚠️ ERROR: {e}\n') 


#============================================================================================================================================
#                      4. COURSE FUNCTIONS
#=============================================================================================================================================

def create_courses_table():
    try:
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS COURSES (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            COURSE_NAME TEXT NOT NULL
        )
        """)
        conn.commit()
        print(Fore.GREEN + "✅ COURSES TABLE CREATED.")
    except Exception as e:
        print(Fore.RED + f"⚠️ ERROR: {e}\n")


def add_course():
    try:
        course_name = input(Fore.CYAN + "ENTER COURSE NAME: ").upper()
        cursor.execute("INSERT INTO COURSES (COURSE_NAME) VALUES (?)", (course_name,))
        conn.commit()
        print(Fore.GREEN + f"📘 COURSE {course_name} ADDED.")
    except Exception as e:
        print(Fore.RED + f"⚠️ ERROR: {e}\n")


def view_courses():
    try:
        cursor.execute("SELECT * FROM COURSES")
        rows = cursor.fetchall()

        if rows:
            table = PrettyTable()
            table.field_names = ["ID", "COURSE_NAME"]
            for row in rows:
                table.add_row(row)

            print(Fore.YELLOW + "\n📚 COURSES LIST:")
            print(Fore.CYAN + str(table))
        else:
            print(Fore.RED + "\n⚠️ NO COURSES FOUND.\n")
    except Exception as e:
        print(Fore.RED + f"⚠️ ERROR: {e}\n")



def delete_course():
    try:
        course_id = int(input(Fore.CYAN + "ENTER COURSE ID TO DELETE: "))
        
        # Check if course exists
        cursor.execute("SELECT COURSE_NAME FROM COURSES WHERE ID=?", (course_id,))
        course = cursor.fetchone()

        if course:
            cursor.execute("DELETE FROM COURSES WHERE ID=?", (course_id,))
            conn.commit()
            print(Fore.GREEN + f"🗑️ COURSE {course[0]} WITH ID {course_id} DELETED.\n")
        else:
            print(Fore.RED + f"❌ COURSE WITH ID {course_id} NOT FOUND.\n")

    except ValueError:
        print(Fore.RED + "❌ ID MUST BE A NUMBER.\n")
    except Exception as e:
        print(Fore.RED + f"⚠️ ERROR: {e}\n")



def link_student_to_course():
    try:
        student_id = int(input(Fore.CYAN + "ENTER STUDENT ID: "))
        course_id = int(input(Fore.CYAN + "ENTER COURSE ID: "))

        cursor.execute("SELECT COURSE_NAME FROM COURSES WHERE ID=?", (course_id,))
        course = cursor.fetchone()

        if course:
            cursor.execute("UPDATE STUDENTS SET COURSE=? WHERE ID=?", (course[0], student_id))
            conn.commit()
            print(Fore.GREEN + f"🔗 STUDENT {student_id} LINKED TO COURSE {course[0]}.")
        else:
            print(Fore.RED + f"❌ COURSE ID {course_id} DOES NOT EXIST.")

    except ValueError:
        print(Fore.RED + "❌ IDS MUST BE NUMBERS.\n")
    except Exception as e:
        print(Fore.RED + f"⚠️ ERROR: {e}\n")   


#===================================================================================================================================
#  5. MENU
# ==================================================================================================================================     

def menu():
    while True:
        print(Fore.MAGENTA + '\n========= STUDENT MANAGEMENT SYSTEM =========')
        print(Fore.CYAN + '1. ADD STUDENTS')
        print(Fore.CYAN + '2. VIEW STUDENTS')
        print(Fore.CYAN + '3. UPDATE STUDENTS')
        print(Fore.CYAN + '4. DELETE STUDENTS')
        print(Fore.CYAN + '5. FIND STUDENTS ABOVE 20 YEARS OLD')
        print(Fore.CYAN + '6. CREATE COURSES TABLE')
        print(Fore.CYAN + '7. ADD COURSE')
        print(Fore.CYAN + '8. VIEW COURSES')
        print(Fore.CYAN + '9. LINK STUDENT TO COURSE')
        print(Fore.CYAN + '10. ADD NEW COLUMN TO STUDENT TABLE')
        print(Fore.CYAN + '11. SEARCH STUDENTS (SINGLE OR MULTIPLE COLUMNS)')
        print(Fore.CYAN + '12. DELETE COURSE')
        print(Fore.CYAN + '13. EXIT')


        choice = input(Fore.YELLOW + 'ENTER CHOICE (1-13): ')

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            find_students_above_20()
        elif choice == "6":
            create_courses_table()
        elif choice == "7":
            add_course()
        elif choice == "8":
            view_courses()
        elif choice == "9":
            link_student_to_course()
        elif choice == "10":
            add_column_to_students()
        elif choice == "11":
            search_students()
        elif choice == "12":
            delete_course()
        elif choice == "13":
            print(Fore.GREEN + "👋 EXITING SYSTEM. GOODBYE!")
            break
        else:
            print(Fore.RED + "❌ INVALID CHOICE, PLEASE TRY AGAIN.")



if __name__ == '__main__':
    try:
        menu()
    except KeyboardInterrupt:
        print(Fore.RED + '\n❌ PROGRAM INTERRUPTED BY USER.')
    finally:
        conn.close()