

from file_handlers import SUBJECTS


def letter_grade(score):
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"



class User:
    def __init__(self, user_id, username, name, role, email="", phone=""):
        self.user_id = user_id
        self.username = username
        self.name = name
        self.role = role
        self.email = email
        self.phone = phone

    def get_role(self):
        return self.role

    def __str__(self):
        return f"{self.role} - {self.name} ({self.user_id})"


# Student Class
class Student(User):
    def __init__(self, user_id, username, name, grades=None, eca=None, email="", phone=""):
        super().__init__(user_id, username, name, "student", email, phone)

        if grades:
            self.grades = grades
        else:
            self.grades = {}
            for subject in SUBJECTS:
                self.grades[subject] = 0

        self.eca = eca if eca else []

    def average_grade(self):
        if not self.grades:
            return 0
        total = sum(self.grades.values())
        return round(total / len(self.grades), 2)

    def display_profile(self):
        try:
            print("\nStudent Profile")
            print("---------------------")
            print("Name:", self.name)
            print("ID:", self.user_id)
            print("Username:", self.username)

            if self.email:
                print("Email:", self.email)
            if self.phone:
                print("Phone:", self.phone)

            print("\nGrades:")
            for subject, mark in self.grades.items():
                print(subject, ":", mark, "-", letter_grade(mark))

            print("Average:", self.average_grade())

            if self.eca:
                print("ECA:", ", ".join(self.eca))
            else:
                print("ECA: None")

        except Exception as e:
            print("Error displaying profile:", e)


# Admin Class
class Admin(User):
    def __init__(self, user_id, username, name, email="", phone=""):
        super().__init__(user_id, username, name, "admin", email, phone)