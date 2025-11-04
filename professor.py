import csv

class Professor:
    def __init__(self, professor_id, name, rank, course_id):
        self.professor_id = professor_id
        self.name = name
        self.rank = rank
        self.course_id = course_id

    @staticmethod
    def load_professors(filename='data/professors.csv'):
        profs = []
        with open(filename, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                profs.append(Professor(**row))
        return profs

    @staticmethod
    def save_professors(profs, filename='data/professors.csv'):
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            fieldnames = ['professor_id', 'name', 'rank', 'course_id']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for p in profs:
                writer.writerow(vars(p))

    @staticmethod
    def add_new_professor(professor_id, name, rank, course_id, filename='data/professors.csv'):
        profs = Professor.load_professors(filename)
        if not professor_id:
            print("Professor ID cannot be empty.")
            return False
        if any(p.professor_id == professor_id for p in profs):
            print("Professor ID already exists.")
            return False
        profs.append(Professor(professor_id, name, rank, course_id))
        Professor.save_professors(profs, filename)
        print("Professor added.")
        return True

    @staticmethod
    def delete_professor(professor_id, filename='data/professors.csv'):
        profs = Professor.load_professors(filename)
        new_list = [p for p in profs if p.professor_id != professor_id]
        if len(new_list) == len(profs):
            print("Professor not found.")
            return False
        Professor.save_professors(new_list, filename)
        print("Professor deleted.")
        return True

    @staticmethod
    def modify_professor_details(professor_id, name=None, rank=None, course_id=None, filename='data/professors.csv'):
        profs = Professor.load_professors(filename)
        found = False
        for p in profs:
            if p.professor_id == professor_id:
                if name is not None: p.name = name
                if rank is not None: p.rank = rank
                if course_id is not None: p.course_id = course_id
                found = True
                break
        if not found:
            print("Professor not found.")
            return False
        Professor.save_professors(profs, filename)
        print("Professor updated.")
        return True

    @staticmethod
    def display_all(filename='data/professors.csv'):
        profs = Professor.load_professors(filename)
        if not profs:
            print("No professors.")
        for p in profs:
            print(f"{p.professor_id} | {p.name} | {p.rank} | {p.course_id}")
