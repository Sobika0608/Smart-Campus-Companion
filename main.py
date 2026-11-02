print("MAIN.PY IS RUNNING!")
from attendance import attendance_calculator
from study_planner import study_planner
from assignments import assignment_manager
from expenses import expense_tracker

while True:
    print("\n=== SMART CAMPUS COMPANION ===")
    print("1. Attendance Risk Checker")
    print("2. Study Planner")
    print("3. Assignment Manager")
    print("4. Expense Tracker")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        attendance_calculator()
    elif choice == "2":
        study_planner()
    elif choice == "3":
        assignment_manager()
    elif choice == "4":
        expense_tracker()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")