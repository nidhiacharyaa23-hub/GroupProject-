

from file_handlers import load_users, load_passwords, load_grades, load_eca
from models import Admin, Student


def login():
    """
    Prompt for credentials, validate against stored data,
    and return an Admin or Student object (or None to quit).
    """
    print("\n  ── Login ──")
    print("  (type 'quit' to exit)\n")

    username = input("  Username: ").strip()

    if username.lower() == "quit":
        return None

    password = input("  Password: ").strip()

    passwords = load_passwords()

    if username not in passwords:
        print("\n  ✗  Username not found.")
        return _retry()

    if passwords[username] != password:
        print("\n  ✗  Incorrect password.")
        return _retry()

    
    users = load_users()


    uid = None
    user_data = None

    for u_id, data in users.items():
        if data["username"] == username:
            uid = u_id
            user_data = data
            break

    if user_data is None:
        print("\n  ✗  User record not found.")
        return _retry()

    role = user_data.get("role", "")

    if role == "admin":
        return Admin(
            user_id=uid,
            username=username,
            name=user_data["name"],
            email=user_data.get("email", ""),
            phone=user_data.get("phone", "")
        )

    elif role == "student":
        grades = load_grades().get(uid, {})
        eca = load_eca().get(uid, [])

        return Student(
            user_id=uid,
            username=username,
            name=user_data["name"],
            grades=grades,
            eca=eca,
            email=user_data.get("email", ""),
            phone=user_data.get("phone", "")
        )

    else:
        print("\n  ✗  Unknown role. Contact administrator.")
        return _retry()


def _retry():
    """Ask user if they want to try again."""
    again = input("\n  Try again? (yes/no): ").strip().lower()
    if again == "yes":
        return login()
    return None