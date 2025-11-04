from student import Student
from course import Course
from professor import Professor
from login import LoginUser

def course_menu():
    while True:
        print("\nCourses")
        print("1. List")
        print("2. Add")
        print("3. Delete")
        print("4. Back")
        print("5. Exit")
        c = input("Select: ")
        if c == '1':
            Course.display_courses()
        elif c == '2':
            cid = input("ID: ")
            name = input("Name: ")
            d = input("Desc: ")
            Course.add_new_course(cid, name, d)
        elif c == '3':
            cid = input("ID to del: ")
            Course.delete_new_course(cid)
        elif c == '4':
            break
        elif c == '5':
            exit()
        else:
            print("Wrong option")

def prof_menu():
    while True:
        print("\nProfessors")
        print("1. List")
        print("2. Add")
        print("3. Delete")
        print("4. Edit")
        print("5. Back")
        print("6. Exit")
        c = input("Select: ")
        if c == '1':
            Professor.display_all()
        elif c == '2':
            pid = input("Email: ")
            name = input("Name: ")
            r = input("Rank: ")
            cid = input("Course ID: ")
            Professor.add_new_professor(pid, name, r, cid)
        elif c == '3':
            pid = input("Email to del: ")
            Professor.delete_professor(pid)
        elif c == '4':
            pid = input("Email to edit: ")
            n = input("New name (Enter skip): ") or None
            r = input("New rank (Enter skip): ") or None
            cid = input("New course (Enter skip): ") or None
            Professor.modify_professor_details(pid, n, r, cid)
        elif c == '5':
            break
        elif c == '6':
            exit()
        else:
            print("Wrong option")

def main():
    print("Welcome to CheckMyGrade (SJSU)")
    while True:
        print("\n1.Student\n2.Courses\n3.Professors\n4.Login\n5.Exit")
        c = input("Pick: ")
        if c == '1':
            s = Student.load_students()
            if not s:
                print("No students")
            for i in s:
                i.display_record()
        elif c == '2':
            course_menu()
        elif c == '3':
            prof_menu()
        elif c == '4':
            u = input("Email: ")
            p = input("Password: ")
            LoginUser.login(u, p)
        elif c == '5':
            break
        else:
            print("Wrong option")

if __name__ == "__main__":
    main()
