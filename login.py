import csv
import hashlib

class LoginUser:
    def __init__(self, user_id, password, role):
        self.user_id = user_id
        self.password = password
        self.role = role

    @staticmethod
    def encrypt_password(password):
        return hashlib.sha256(password.encode()).hexdigest()

    @staticmethod
    def verify_password(stored_hash, input_password):
        return stored_hash == hashlib.sha256(input_password.encode()).hexdigest()

    @staticmethod
    def register(user_id, password, role, filename='data/login.csv'):
        encrypted = LoginUser.encrypt_password(password)
        with open(filename, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([user_id, encrypted, role])
        print(f"User {user_id} registered successfully!")

    @staticmethod
    def login(user_id, password, filename='data/login.csv'):
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == user_id and LoginUser.verify_password(row[1], password):
                    print("Login successful!")
                    return True
        print("Login failed.")
        return False
