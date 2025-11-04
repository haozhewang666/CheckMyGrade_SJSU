import csv

class Student:
    def __init__(self, email, first_name, last_name, course_id, grade, marks):
        self.email = email
        self.first_name = first_name
        self.last_name = last_name
        self.course_id = course_id
        self.grade = grade
        self.marks = marks

    @staticmethod
    def load_students(filename='data/students.csv'):
        students = []
        with open(filename, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append(Student(**row))
        return students


    @staticmethod
    def save_students(students, filename='data/students.csv'):
        with open(filename, mode='w', newline='') as file:
            fieldnames = ['email', 'first_name', 'last_name', 'course_id', 'grade', 'marks']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for s in students:
                writer.writerow(vars(s))

    def display_record(self):
        print(f"{self.first_name} {self.last_name} ({self.email}) - {self.course_id}: {self.grade} ({self.marks})")
