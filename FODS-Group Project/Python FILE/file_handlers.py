

import os



BASE_DIR = os.path.dirname(os.path.abspath(__file__))

USERS_FILE = os.path.join(BASE_DIR, "users.txt")
GRADES_FILE = os.path.join(BASE_DIR, "grades.txt")
ECA_FILE = os.path.join(BASE_DIR, "eca.txt")
PASSWORDS_FILE = os.path.join(BASE_DIR, "passwords.txt")

SUBJECTS = ["Math", "Python", "English", "IT", "Multimedia"]




def ensure_files():
    for file in [USERS_FILE, GRADES_FILE, ECA_FILE, PASSWORDS_FILE]:
        if not os.path.exists(file):
            with open(file, "w"):
                pass




def load_users():
    ensure_files()
    users = {}

    with open(USERS_FILE, "r") as f:
        for line in f:
            parts = line.strip().split("|")

            if len(parts) >= 4:
                uid = parts[0]

                users[uid] = {
                    "username": parts[1],
                    "name": parts[2],
                    "role": parts[3],
                    "email": parts[4] if len(parts) > 4 else "",
                    "phone": parts[5] if len(parts) > 5 else ""
                }

    return users


def save_users(users):
    with open(USERS_FILE, "w") as f:
        for uid, data in users.items():
            f.write(
                f"{uid}|{data['username']}|{data['name']}|{data['role']}|"
                f"{data.get('email','')}|{data.get('phone','')}\n"
            )


def get_next_user_id(users):
    if not users:
        return "U001"

    nums = []
    for uid in users:
        if uid.startswith("U"):
            try:
                nums.append(int(uid[1:]))
            except ValueError:
                continue

    return f"U{max(nums) + 1:03d}" if nums else "U001"




def load_passwords():
    ensure_files()
    passwords = {}

    with open(PASSWORDS_FILE, "r") as f:
        for line in f:
            if "|" in line:
                username, pwd = line.strip().split("|", 1)
                passwords[username] = pwd

    return passwords


def save_passwords(passwords):
    with open(PASSWORDS_FILE, "w") as f:
        for username, pwd in passwords.items():
            f.write(f"{username}|{pwd}\n")




def load_grades():
    ensure_files()
    grades = {}

    with open(GRADES_FILE, "r") as f:
        for line in f:
            parts = line.strip().split("|")

            if len(parts) == len(SUBJECTS) + 1:
                uid = parts[0]
                marks = {}

                for i, subject in enumerate(SUBJECTS):
                    try:
                        marks[subject] = float(parts[i + 1])
                    except ValueError:
                        marks[subject] = 0

                grades[uid] = marks

    return grades


def save_grades(grades):
    with open(GRADES_FILE, "w") as f:
        for uid, marks in grades.items():
            values = [str(marks.get(s, 0)) for s in SUBJECTS]
            f.write(uid + "|" + "|".join(values) + "\n")




def load_eca():
    ensure_files()
    eca = {}

    with open(ECA_FILE, "r") as f:
        for line in f:
            parts = line.strip().split("|")
            uid = parts[0]

            if len(parts) > 1 and parts[1]:
                eca[uid] = [a.strip() for a in parts[1].split(",") if a.strip()]
            else:
                eca[uid] = []

    return eca


def save_eca(eca):
    with open(ECA_FILE, "w") as f:
        for uid, activities in eca.items():
            f.write(uid + "|" + ",".join(activities) + "\n")