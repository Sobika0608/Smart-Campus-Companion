
def attendance_calculator():
    print("\n--- Attendance Risk Checker ---")

    subject = input("Enter subject name: ")
    total = int(input("Enter total classes conducted: "))
    attended = int(input("Enter classes attended: "))

    if total <= 0 or attended < 0 or attended > total:
        print("Invalid class numbers")

    else:
        percentage = attended / total * 100

        print("\nSubject:", subject)
        print("Attendance:", round(percentage, 2), "%")

        if percentage >= 85:
            print("Risk Status: Safe")
            print("You have reached the 85% target.")

        else:
            print("Risk Status: Attendance below target")

            extra_classes = 0
            future_total = total
            future_attended = attended

            while future_attended / future_total * 100 < 85:
                extra_classes = extra_classes + 1
                future_attended = future_attended + 1
                future_total = future_total + 1

            print("More classes to attend:", extra_classes)
            print("Attend these classes without missing any.")
