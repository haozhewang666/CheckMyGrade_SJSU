import os, csv, random, hashlib

base_dir = os.path.dirname(__file__)
data_dir = os.path.join(base_dir, "data")
os.makedirs(data_dir, exist_ok=True)

first_names = [
    "Alice","Bob","Charlie","Diana","Ethan","Fiona","George","Helen","Ian","Julia",
    "Wei","Li","Hao","Jing","Ming","Yan","Zhi","Chen","Xiao","Qian",
    "Yuki","Hiroshi","Sakura","Takumi","Aiko","Daichi","Rina","Sota","Kenta","Mio",
    "Arjun","Priya","Ravi","Anjali","Kiran","Deepak","Sneha","Amit","Neha","Rahul",
    "Ivan","Olga","Dmitri","Svetlana","Nikolai","Tatiana","Sergei","Elena","Vladimir","Natalia",
    "Jae","Min","Soo","Hyun","Bo","Ling","Tao","Mei","Anya","Ilya",
    "Fatima","Omar","Leila","Zain","Yara","Hassan","Noor","Aditya","Rohit","Sana"
]
last_names = [
    "Smith","Johnson","Williams","Brown","Jones","Miller","Davis",
    "Zhang","Wang","Li","Liu","Chen","Yang","Zhao","Wu","Xu","Sun",
    "Tanaka","Suzuki","Kobayashi","Sato","Nakamura","Ito","Yamamoto","Kato","Matsumoto",
    "Patel","Kumar","Sharma","Gupta","Reddy","Mehta","Nair","Joshi","Rao","Iyer",
    "Ivanov","Petrov","Sidorov","Smirnov","Volkov","Morozov","Kuznetsov","Popov","Vasiliev",
    "Kim","Park","Choi","Kang","Han","Huang","Lin","Zhou","Ma","Gao",
    "Haddad","Khan","Singh","Bose","Ali","Rahman","Farooq","Das","Batra","Kapoor"
]

courses = [
    ("DATA200","Data Science","Foundations of data science with Python"),
    ("CS146","Data Structures","Analysis and implementation of data structures"),
    ("MATH161","Statistics","Probability and statistical inference"),
    ("EE282","Machine Learning","Signals & ML applications"),
    ("CMPE180","Database Systems","Relational databases and SQL"),
    ("BIO101","Biology","Introductory biology"),
    ("BUS220","Business Analytics","Analytics for business decisions"),
    ("PHYS150","Physics I","Classical mechanics"),
    ("CHEM110","Chemistry","General chemistry principles"),
    ("ART130","Design Thinking","Human-centered design principles"),
    ("ENG201","Academic Writing","Advanced composition"),
    ("HIST210","World History","Modern world history")
]

prof_titles = ["Professor","Associate Professor","Assistant Professor","Senior Lecturer","Lecturer"]

with open(os.path.join(data_dir, "courses.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["course_id","course_name","description"])
    for cid, name, desc in courses:
        w.writerow([cid, name, desc])

professors = []
num_profs = 30
for i in range(num_profs):
    f = random.choice(first_names)
    l = random.choice(last_names)
    email = f"{f.lower()}.{l.lower()}{i}@sjsu.edu"
    rank = random.choice(prof_titles)
    course_id = random.choice(courses)[0]
    professors.append([email, f"{f} {l}", rank, course_id])

with open(os.path.join(data_dir, "professors.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["professor_id","name","rank","course_id"])
    w.writerows(professors)

num_students = 1200
students = []
for i in range(num_students):
    f = random.choice(first_names)
    l = random.choice(last_names)
    email = f"{f.lower()}.{l.lower()}{i}@sjsu.edu"
    course_id = random.choice(courses)[0]
    marks = random.randint(40, 100)
    if marks >= 90: grade = "A"
    elif marks >= 80: grade = "B"
    elif marks >= 70: grade = "C"
    elif marks >= 60: grade = "D"
    else: grade = "F"
    students.append([email, f, l, course_id, grade, marks])

with open(os.path.join(data_dir, "students.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["email","first_name","last_name","course_id","grade","marks"])
    w.writerows(students)

password_hash = hashlib.sha256("Welcome12#_".encode()).hexdigest()
login_rows = [["user_id","password","role"]]
for p in professors:
    login_rows.append([p[0], password_hash, "professor"])
num_student_logins = min(1500, num_students)
for i in range(num_student_logins):
    login_rows.append([students[i][0], password_hash, "student"])

with open(os.path.join(data_dir, "login.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerows(login_rows)

print("Generated OK: courses(12), professors(30), students(1200), logins({}).".format(len(login_rows)-1))
