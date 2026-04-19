# analytics.py

import os

try:
    import matplotlib.pyplot as plt
    import pandas as pd
    ANALYTICS_AVAILABLE = True
except ImportError:
    ANALYTICS_AVAILABLE = False

from file_handlers import load_users, load_grades, load_eca, SUBJECTS, BASE_DIR


# ── Build DataFrame ───────────────────────────────────────

def build_dataframe():
    if not ANALYTICS_AVAILABLE:
        return None

    users = load_users()
    grades = load_grades()
    eca = load_eca()

    rows = []

    for uid, data in users.items():
        if data["role"] != "student":
            continue

        g = grades.get(uid, {})
        avg = sum(g.values()) / len(g) if g else 0

        row = {
            "uid": str(uid),
            "name": data["name"],
            "average": round(avg, 2),
            "eca_count": len(eca.get(uid, []))
        }

        for s in SUBJECTS:
            row[s] = g.get(s, 0)

        rows.append(row)

    return pd.DataFrame(rows)


# ── Grade Helper ──────────────────────────────────────────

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


# ── Text Reports ──────────────────────────────────────────

def show_grade_summary():
    df = build_dataframe()
    if df is None or df.empty:
        print("No data.")
        return

    print("\nGrade Summary:")
    for _, row in df.iterrows():
        print(row["name"], "- Avg:", row["average"], letter(row["average"]))


def show_subject_averages():
    df = build_dataframe()
    if df is None or df.empty:
        print("No data.")
        return

    print("\nSubject Averages:")
    for s in SUBJECTS:
        avg = df[s].mean()
        print(s, ":", round(avg, 1), letter(avg))


def show_eca_analysis():
    users = load_users()
    eca = load_eca()

    print("\nECA Analysis:")

    found = False
    for uid, acts in eca.items():
        if uid in users and users[uid]["role"] == "student":
            found = True
            print(users[uid]["name"], "-", len(acts), "activities")

    if not found:
        print("No ECA data found.")


def performance_alerts(threshold=50):
    df = build_dataframe()
    if df is None or df.empty:
        print("No data.")
        return

    print("\nStudents below", threshold, "%:")

    found = False
    for _, row in df.iterrows():
        if row["average"] < threshold:
            found = True
            print(row["name"], "-", row["average"])

    if not found:
        print("None 🎉")


def eca_vs_performance():
    df = build_dataframe()
    if df is None or df.empty:
        print("No data.")
        return

    high = df[df["eca_count"] >= 3]["average"]
    low = df[df["eca_count"] < 3]["average"]

    h_avg = high.mean() if not high.empty else 0
    l_avg = low.mean() if not low.empty else 0

    print("\nECA vs Performance:")
    print("3+ activities avg:", round(h_avg, 2))
    print("<3 activities avg:", round(l_avg, 2))


# ── Charts ────────────────────────────────────────────────

def plot_subject_averages():
    df = build_dataframe()
    if df is None or df.empty:
        print("No data.")
        return

    avgs = [df[s].mean() for s in SUBJECTS]

    plt.figure()
    plt.bar(SUBJECTS, avgs, color=["#378ADD", "#1D9E75", "#D85A30", "#7F77DD", "#BA7517"])
    plt.title("Subject Averages")
    plt.xlabel("Subjects")
    plt.ylabel("Marks")
    plt.ylim(0, 100)

    path = os.path.join(BASE_DIR, "subject_avg.png")
    plt.savefig(path)
    plt.show()       # ← opens chart on screen
    plt.close()

    print("Chart saved:", path)


def plot_eca_scatter():
    df = build_dataframe()
    if df is None or df.empty:
        print("No data.")
        return

    plt.figure()
    plt.scatter(df["eca_count"], df["average"], color="#378ADD", s=100)
    plt.xlabel("ECA Count")
    plt.ylabel("Average Marks")
    plt.title("ECA vs Performance")
    plt.ylim(0, 100)

    path = os.path.join(BASE_DIR, "eca_scatter.png")
    plt.savefig(path)
    plt.show()       # ← opens chart on screen
    plt.close()

    print("Chart saved:", path)


# ── Menu ──────────────────────────────────────────────────

def analytics_menu():
    if not ANALYTICS_AVAILABLE:
        print("⚠ Install required libraries first:")
        print("pip install matplotlib pandas")
        return

    while True:
        print("\nAnalytics Menu")
        print("1. Grade Summary")
        print("2. Subject Averages")
        print("3. ECA Analysis")
        print("4. Performance Alerts")
        print("5. ECA vs Performance")
        print("6. Subject Average Chart")
        print("7. ECA Scatter Chart")
        print("0. Back")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            show_grade_summary()
        elif choice == "2":
            show_subject_averages()
        elif choice == "3":
            show_eca_analysis()
        elif choice == "4":
            t = input("Enter threshold (default 50): ").strip()
            try:
                threshold = float(t) if t else 50
            except ValueError:
                threshold = 50
            performance_alerts(threshold)
        elif choice == "5":
            eca_vs_performance()
        elif choice == "6":
            plot_subject_averages()
        elif choice == "7":
            plot_eca_scatter()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")