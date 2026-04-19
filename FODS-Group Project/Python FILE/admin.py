

import re
from file_handlers import (
    load_users, save_users,
    load_passwords, save_passwords,
    load_grades, save_grades,
    load_eca, save_eca,
    get_next_user_id, SUBJECTS
)
from models import Admin




def valid_email(email):
    return bool(re.match(r"[^@]+@[^@]+\.[^@]+", email))


def valid_phone(phone):
    return bool(re.match(r"^\d{10}$", phone))


def letter(score):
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
    return "F"




def admin_menu(admin: Admin):
    while True:
        print("\n--------------------------")
        print("Admin Dashboard -", admin.name)
        print("--------------------------")
        print("1. Add User")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Insights")
        print("6. Analytics")
        print("7. Logout")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_user()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            view_insights()
        elif choice == "6":
            try:
                from analytics import analytics_menu
                analytics_menu()
            except ImportError:
                print("Analytics module not found.")
        elif choice == "7":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")




def add_user():
    users = load_users()
    passwords = load_passwords()

    print("\nAdd New User")

    name = input("Name: ").strip()
    role = input("Role (admin/student): ").strip().lower()
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone: ").strip()

    if not name or not username or not password:
        print("Required fields missing.")
        return

    if role not in ["admin", "student"]:
        print("Invalid role.")
        return

    if username in passwords:
        print("Username already exists.")
        return

    if email and not valid_email(email):
        print("Invalid email. Skipping.")
        email = ""

    if phone and not valid_phone(phone):
        print("Invalid phone. Skipping.")
        phone = ""

    uid = str(get_next_user_id(users))  

    users[uid] = {
        "username": username,
        "name": name,
        "role": role,
        "email": email,
        "phone": phone
    }

    passwords[username] = password

    save_users(users)
    save_passwords(passwords)

    if role == "student":
        grades = load_grades()
        eca = load_eca()

        grades[uid] = {s: 0 for s in SUBJECTS}
        eca[uid] = []

        save_grades(grades)
        save_eca(eca)

    print("User added with ID:", uid)




def view_students():
    users = load_users()
    grades = load_grades()

    print("\nStudents List:")

    found = False

    for uid, data in users.items():
        if data["role"] == "student":
            found = True
            g = grades.get(uid, {})
            avg = sum(g.values()) / len(g) if g else 0
            print(uid, "-", data["name"], "- Avg:", round(avg, 1), letter(avg))

    if not found:
        print("No students found.")




def update_student():
    users = load_users()
    grades = load_grades()
    eca = load_eca()

    uid = input("Enter student ID: ").strip()

    if uid not in users or users[uid]["role"] != "student":
        print("Student not found.")
        return

    data = users[uid]

    print("\n1. Update Info")
    print("2. Update Grades")
    print("3. Update ECA")

    choice = input("Choice: ").strip()

    if choice == "1":
        name = input("New name: ").strip()
        email = input("New email: ").strip()
        phone = input("New phone: ").strip()

        if name:
            data["name"] = name
        if email:
            if valid_email(email):
                data["email"] = email
            else:
                print("Invalid email. Skipped.")
        if phone:
            if valid_phone(phone):
                data["phone"] = phone
            else:
                print("Invalid phone. Skipped.")

        users[uid] = data
        save_users(users)
        print("Updated.")

    elif choice == "2":
        current = grades.get(uid, {s: 0 for s in SUBJECTS})

        for subject in SUBJECTS:
            mark = input(f"{subject}: ").strip()
            if mark:
                try:
                    m = float(mark)
                    if 0 <= m <= 100:
                        current[subject] = m
                    else:
                        print(f"{subject}: must be 0–100")
                except ValueError:
                    print(f"{subject}: invalid number")

        grades[uid] = current
        save_grades(grades)
        print("Grades updated.")

    elif choice == "3":
        raw = input("Enter activities (comma separated): ")
        eca[uid] = [a.strip() for a in raw.split(",") if a.strip()]
        save_eca(eca)
        print("ECA updated.")

    else:
        print("Invalid option.")




def delete_student():
    users = load_users()
    passwords = load_passwords()
    grades = load_grades()
    eca = load_eca()

    uid = input("Enter student ID: ").strip()

    if uid not in users or users[uid]["role"] != "student":
        print("Student not found.")
        return

    username = users[uid]["username"]

    del users[uid]
    passwords.pop(username, None)
    grades.pop(uid, None)
    eca.pop(uid, None)

    save_users(users)
    save_passwords(passwords)
    save_grades(grades)
    save_eca(eca)

    print("Student deleted.")




def view_insights():
    users = load_users()
    grades = load_grades()

    students = [uid for uid, d in users.items() if d["role"] == "student"]

    if not students:
        print("No data.")
        return

    total_avg = []

    for uid in students:
        g = grades.get(uid, {})
        if g:
            avg = sum(g.values()) / len(g)
            total_avg.append(avg)

    if total_avg:
        class_avg = sum(total_avg) / len(total_avg)
        print("\nClass Average:", round(class_avg, 2), letter(class_avg))
    else:
        print("No grade data available.")

    print("Total Students:", len(students))