

import re
from file_handlers import (
    load_grades, load_eca, save_eca,
    load_users, save_users,
    load_passwords, save_passwords
)
from models import Student, letter_grade




def valid_email(email):
    return bool(re.match(r"[^@]+@[^@]+\.[^@]+", email))


def valid_phone(phone):
    return bool(re.match(r"^\d{10}$", phone))




def student_menu(student: Student):
    while True:
        print("\n" + "─" * 30)
        print(f" Student Portal - {student.name}")
        print("─" * 30)
        print("1. View Profile")
        print("2. View Grades")
        print("3. View ECA")
        print("4. Update Info")
        print("5. Update ECA")
        print("6. Change Password")
        print("7. Logout")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            refresh(student)
            student.display_profile()

        elif choice == "2":
            refresh(student)
            show_grades(student)

        elif choice == "3":
            refresh(student)
            show_eca(student)

        elif choice == "4":
            update_info(student)

        elif choice == "5":
            update_eca(student)

        elif choice == "6":
            change_password(student)

        elif choice == "7":
            print("\nLogged out successfully.")
            break

        else:
            print("Invalid choice.")




def refresh(student):
    student.grades = load_grades().get(student.user_id, {})
    student.eca = load_eca().get(student.user_id, [])




def show_grades(student):
    if not student.grades:
        print("\nNo grades found.")
        return

    print("\nGrades:")
    print("-" * 30)

    for subject, mark in student.grades.items():
        print(f"{subject:<12}: {mark:<5} ({letter_grade(mark)})")

    print("-" * 30)
    print("Average:", round(student.average_grade(), 2))




def show_eca(student):
    print("\nECA Activities:")
    if not student.eca:
        print("None")
        return

    for i, act in enumerate(student.eca, 1):
        print(f"{i}. {act}")




def update_info(student):
    users = load_users()

    if student.user_id not in users:
        print("Record not found.")
        return

    data = users[student.user_id]

    print("\nUpdate Info (press Enter to skip)")

    name = input("Name  : ").strip()
    email = input("Email : ").strip()
    phone = input("Phone : ").strip()

    if name:
        data["name"] = name
        student.name = name

    if email:
        if valid_email(email):
            data["email"] = email
            student.email = email
        else:
            print("Invalid email format.")

    if phone:
        if valid_phone(phone):
            data["phone"] = phone
            student.phone = phone
        else:
            print("Phone must be 10 digits.")

    users[student.user_id] = data
    save_users(users)

    print("Info updated successfully.")




def update_eca(student):
    eca_all = load_eca()
    current = eca_all.get(student.user_id, [])

    print("\nCurrent ECA:", ", ".join(current) if current else "None")
    print("\n1. Add")
    print("2. Remove")
    print("3. Replace")
    print("0. Cancel")

    choice = input("\nEnter choice: ").strip()

    if choice == "1":
        act = input("Enter activity: ").strip()
        if act and act not in current:
            current.append(act)
            print("Added.")
        else:
            print("Invalid or already exists.")

    elif choice == "2":
        act = input("Enter activity to remove: ").strip()
        if act in current:
            current.remove(act)
            print("Removed.")
        else:
            print("Not found.")

    elif choice == "3":
        raw = input("Enter activities (comma separated): ").strip()

        
        current = [a.strip() for a in raw.split(",") if a.strip()]
        print("ECA updated.")

    elif choice == "0":
        return

    else:
        print("Invalid choice.")
        return

    eca_all[student.user_id] = current
    save_eca(eca_all)
    student.eca = current




def change_password(student):
    passwords = load_passwords()

    old = input("Current password: ").strip()

    if passwords.get(student.username) != old:
        print("Wrong password.")
        return

    new = input("New password: ").strip()
    confirm = input("Confirm password: ").strip()

    if not new:
        print("Password cannot be empty.")
        return

    if new != confirm:
        print("Passwords do not match.")
        return

    passwords[student.username] = new
    save_passwords(passwords)

    print("Password changed successfully.")