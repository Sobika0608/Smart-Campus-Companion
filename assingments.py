
def assignment_manager():

    assignments = []
    deadlines = []
    subjects = []

    while True:
        print("\n===== ASSIGNMENT MANAGER =====")
        print("1. Add Assignment")
        print("2. View Assignments")
        print("3. View Pending Assignments")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":

            subject = input("Enter subject name: ")
            task = input("Enter assignment name: ")
            deadline = input("Enter deadline: ")

            subjects.append(subject)
            assignments.append(task)
            deadlines.append(deadline)

            print("Assignment added successfully!")

        elif choice == "2":

            if len(assignments) == 0:
                print("No assignments available.")

            else:
                for i in range(len(assignments)):
                    print("\nSubject:", subjects[i])
                    print("Assignment:", assignments[i])
                    print("Deadline:", deadlines[i])

        elif choice == "3":

            if len(assignments) == 0:
                print("No pending assignments.")

            else:
                print("\nPENDING ASSIGNMENTS")

                for i in range(len(assignments)):
                    print(assignments[i], "- Due:", deadlines[i])

        elif choice == "4":
            print("Returning...")
            break

        else:
            print("Invalid choice. Try again.")


assignment_manager()