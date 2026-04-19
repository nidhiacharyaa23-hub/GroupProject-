"""
main.py
───────
Entry point for the Student Profile Management System.

Module  : UFCFK1-15-0  Fundamentals of Data Science
Tutor   : Saurav Gautam
Year    : 2025/2026
Weight  : 40%  (Portfolio)

Run with:
    python main.py
"""

from auth import login
from admin import admin_menu
from student import student_menu
from models import Admin, Student


def main():
    print("\n" + "═" * 45)
    print("  STUDENT PROFILE MANAGEMENT SYSTEM")
    print("  Fundamentals of Data Science")
    print("═" * 45)

    _seed_default_admin()

    while True:
        try:
            user = login()
        except Exception as e:
            print(f"\n  ✗  Login error: {e}")
            continue

        if user is None:
            break

        try:
            if isinstance(user, Admin):
                admin_menu(user)
            elif isinstance(user, Student):
                student_menu(user)
            else:
                print("Unknown user type.")
        except Exception as e:
            print(f"\n  ✗  Unexpected error: {e}. Returning to login.")

        try:
            again = input("\n  Login again? (yes/no): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            again = "no"

        if again != "yes":
            print("\n  Thank you for using SPMS. Goodbye!\n")
            break


def _seed_default_admin():
    """
    On first run (no admin exists), create a default admin account
    and 3 sample students.
    """
    from file_handlers import (
        load_users, save_users,
        load_passwords, save_passwords,
        load_grades, save_grades,
        load_eca, save_eca,
        get_next_user_id, SUBJECTS
    )

    users     = load_users()
    passwords = load_passwords()
    grades    = load_grades()
    eca       = load_eca()

   
    if not any(d.get("role") == "admin" for d in users.values()):

        uid = get_next_user_id(users)
        users[uid] = {
            "username": "admin",
            "name":     "System Admin",
            "role":     "admin",
            "email":    "",
            "phone":    ""
        }
        passwords["admin"] = "admin123"

        save_users(users)
        save_passwords(passwords)

        print("\n  ┌─────────────────────────────────────────┐")
        print("  │  First-run: default admin account created │")
        print("  │  Username : admin                         │")
        print("  │  Password : admin123                      │")
        print("  │  ⚠  Change this password after login!    │")
        print("  └─────────────────────────────────────────┘\n")

    
    sample_students = [
        {
            "username": "bishakha01",
            "name":     "Bishakha Rajya Laxmi Shah",
            "email":    "bishakha@school.edu",
            "phone":    "9800000001",
            "password": "bishakha123",
            "grades":   {"Math": 88, "Python": 92, "English": 75, "IT": 85, "Multimedia": 90},
            "eca":      ["Chess Club", "Debate Team"]
        },
        {
            "username": "nidhi02",
            "name":     "Nidhi Acharya",
            "email":    "nidhi@school.edu",
            "phone":    "9800000002",
            "password": "bishakha123",
            "grades":   {"Math": 65, "Python": 70, "English": 60, "IT": 72, "Multimedia": 68},
            "eca":      ["Football", "Photography"]
        },
        {
            "username": "atna03",
            "name":     "Atna Senchuri Rai",
            "email":    "atna@school.edu",
            "phone":    "9800000003",
            "password": "atna123",
            "grades":   {"Math": 95, "Python": 98, "English": 91, "IT": 97, "Multimedia": 93},
            "eca":      ["Robotics Club", "Science Fair", "Coding Club"]
        },

        {
            "username": "eli03",
            "name":     "eli",
            "email":    "eli@school.edu",
            "phone":    "9800000004",
            "password": "eli123",
            "grades":   {"Math": 95, "Python": 98, "English": 91, "IT": 97, "Multimedia": 93},
            "eca":      ["Robotics Club", "Science Fair", "Coding Club"]
        },

        
    ]

    
    existing_usernames = {d["username"] for d in users.values()}
    added = []

   
    users = load_users()

    for student in sample_students:
        if student["username"] in existing_usernames:
            continue

        uid = get_next_user_id(users)

        users[uid] = {
            "username": student["username"],
            "name":     student["name"],
            "role":     "student",
            "email":    student["email"],
            "phone":    student["phone"]
        }

        passwords[student["username"]] = student["password"]

        grades[uid] = {s: student["grades"].get(s, 0) for s in SUBJECTS}
        eca[uid]    = student["eca"]

        existing_usernames.add(student["username"])
        added.append(student)

    if added:
        save_users(users)
        save_passwords(passwords)
        save_grades(grades)
        save_eca(eca)

        print("  ┌─────────────────────────────────────────────┐")
        print("  │        Sample student accounts created        │")
        print("  ├──────────────┬──────────────┬────────────────┤")
        print("  │   Name       │   Username   │   Password     │")
        print("  ├──────────────┼──────────────┼────────────────┤")
        for s in added:
            print(f"  │ {s['name']:<12} │ {s['username']:<12} │ {s['password']:<14} │")
        print("  └──────────────┴──────────────┴────────────────┘\n")


if __name__ == "__main__":
    main()