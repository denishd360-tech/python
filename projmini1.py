
import sqlite3

con = sqlite3.connect("miniproject.db")
c = con.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS student(
    student_id TEXT PRIMARY KEY,
    name TEXT,
    password TEXT,
    age INT,
    malayalam INTEGER,
    english INTEGER,
    hindi INTEGER,
    maths INTEGER,
    it INTEGER

)
""")
def calculate_grade(avrg):
    if avrg >= 90:
        return "A+"
    elif avrg >= 80:
        return "A"
    elif avrg >= 70:
        return "B"
    elif avrg >= 60:
        return "C"
    elif avrg >= 50:
        return "D"
    else:
        return "F"

def add_student():
    sid=input("Enter student ID: ")
    name=input("Enter name: ")
    pwd=input("Enter password: ")
    age=int(input("Enter age: "))

    m1=input(" Malayalam: ")
    m2=input(" English: ")
    m3=input(" Hindi: ")
    m4=input(" Maths: ")
    m5=input(" it: ")

    c.execute("""
        INSERT INTO student VALUES (?,?,?,?,?,?,?,?,?)
        """, (sid, name, pwd, age, m1, m2, m3, m4, m5))

    con.commit()
    print(" Student Added Successfully")


def view_result():
    sid = input("Enter Student ID: ")
    pwd = input("Enter Password: ")

    c.execute("SELECT * FROM student WHERE student_id=? AND password=?", (sid, pwd))
    data = c.fetchone()

    if data:
        total = data[4] + data[5] + data[6] + data[7] + data[8]
        avrg = total / 5
        grade = calculate_grade(avrg)

        print("\n--- RESULT ---")
        print("Name:", data[1])
        print("Malayalam:", data[4])
        print("English:", data[5])
        print("Hindi:", data[6])
        print("Maths:", data[7])
        print("IT:", data[8])
        print("Total:", total)
        print("Average:", avrg)
        print("Grade:", grade)
    else:
        print(" Invalid Login")


while True:
    print("\n===== STUDENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Result")
    print("3. Exit")

    choice = int(input("Enter choice: "))

    if choice==1:
        add_student()
    elif choice==2:
        view_result()
    elif choice==3:
        print("Exit")
        break
    else:
        print("Invalid choice")