
def study_planner():
    print("\n--- Study Planner ---")

    subject = input("Enter subject name: ")
    chapters = int(input("Enter total chapters to study: "))
    days = int(input("Enter number of days available: "))

    if chapters <= 0 or days <= 0:
        print("Please enter numbers greater than zero.")

    else:
        daily_target = chapters // days
        extra_chapters = chapters % days

        print("\nSubject:", subject)
        print("Total chapters:", chapters)
        print("Days available:", days)
        print("Chapters to study each day:", daily_target)
        print("Extra chapters to distribute:", extra_chapters)

        print("\nYour study plan:")

        day = 1

        while day <= days:
            if day <= extra_chapters:
                print("Day", day, ":", daily_target + 1, "chapters")
            else:
                print("Day", day, ":", daily_target, "chapters")

            day = day + 1
