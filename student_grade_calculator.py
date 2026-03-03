def calculate_grade():
    try:
        subjects = int(input("Enter number of subjects: "))
    except ValueError:
        print("Invalid input!")
        return

    total = 0

    for i in range(1, subjects + 1):
        while True:
            try:
                marks = int(input(f"Enter marks for subject {i}: "))
                if 0 <= marks <= 100:
                    total += marks
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Enter valid number!")

    average = total / subjects

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    print("\n=== Result ===")
    print("Total Marks:", total)
    print("Average Percentage:", average)
    print("Grade:", grade)

if __name__ == "__main__":
    calculate_grade()