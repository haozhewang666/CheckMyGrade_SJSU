import csv

class Course:
    def __init__(self, course_id, course_name, description):
        self.course_id = course_id
        self.course_name = course_name
        self.description = description

    @staticmethod
    def load_courses(filename='data/courses.csv'):
        courses = []
        with open(filename, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                courses.append(Course(**row))
        return courses

    @staticmethod
    def save_courses(courses, filename='data/courses.csv'):
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            fieldnames = ['course_id', 'course_name', 'description']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for c in courses:
                writer.writerow(vars(c))

    @staticmethod
    def add_new_course(course_id, course_name, description, filename='data/courses.csv'):
        courses = Course.load_courses(filename)
        if not course_id:
            print("Course ID cannot be empty.")
            return False
        if any(c.course_id == course_id for c in courses):
            print("Course ID already exists.")
            return False
        courses.append(Course(course_id, course_name, description))
        Course.save_courses(courses, filename)
        print("Course added.")
        return True

    @staticmethod
    def delete_new_course(course_id, filename='data/courses.csv'):
        courses = Course.load_courses(filename)
        new_list = [c for c in courses if c.course_id != course_id]
        if len(new_list) == len(courses):
            print("Course not found.")
            return False
        Course.save_courses(new_list, filename)
        print("Course deleted.")
        return True

    @staticmethod
    def display_courses(filename='data/courses.csv'):
        courses = Course.load_courses(filename)
        if not courses:
            print("No courses.")
        for c in courses:
            print(f"{c.course_id} | {c.course_name} | {c.description}")
