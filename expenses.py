
def expense_tracker():

    expenses = []
    categories = []

    while True:
        print("\n===== STUDENT EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expenses")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":

            category = input("Enter expense category: ")
            amount = float(input("Enter amount in rupees: "))

            categories.append(category)
            expenses.append(amount)

            print("Expense added successfully!")

        elif choice == "2":

            if len(expenses) == 0:
                print("No expenses recorded.")

            else:
                print("\n----- YOUR EXPENSES -----")

                for i in range(len(expenses)):
                    print(categories[i], "- Rs.", expenses[i])

        elif choice == "3":

            total = 0

            for amount in expenses:
                total = total + amount

            print("Total Expenses: Rs.", total)

        elif choice == "4":
            print("Returning...")
            break

        else:
            print("Invalid choice. Try again.")


expense_tracker()