
# Student Grade Analyzer Using Python

subjects = ["Python", "Maths", "English", "Physics", "Chemistry"]

students = []


# Function to calculate grade
def calculate_grade(average):

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# Function to analyze student
def analyze_student(name, marks):

    total = sum(marks)
    average = total / len(marks)
    percentage = (total / (len(marks) * 100)) * 100

    grade = calculate_grade(average)

    if all(mark >= 33 for mark in marks):
        result = "PASS"
    else:
        result = "FAIL"

    student = {
        "name": name,
        "total": total,
        "average": average,
        "percentage": percentage,
        "grade": grade,
        "result": result
    }

    return student


# Main Program
print("================================")
print("     STUDENT GRADE ANALYZER")
print("================================")

while True:

    name = input("\nEnter Student Name: ")

    marks = []

    for subject in subjects:

        while True:
            try:
                mark = float(input(f"Enter {subject} Marks (0-100): "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Please enter marks between 0 and 100.")

            except ValueError:
                print("Invalid input! Enter numeric marks.")

    student = analyze_student(name, marks)

    students.append(student)

    print("\n========== RESULT ==========")
    print("Name:", student["name"])
    print("Total Marks:", student["total"], "/ 500")
    print("Average:", round(student["average"], 2))
    print("Percentage:", round(student["percentage"], 2), "%")
    print("Grade:", student["grade"])
    print("Result:", student["result"])
    print("============================")

    choice = input("\nAdd another student? (yes/no): ").lower()

    if choice != "yes":
        break


# Final Performance Report
print("\n======= FINAL STUDENT REPORT =======")

for student in students:

    print(
        student["name"],
        "| Grade:", student["grade"],
        "| Result:", student["result"],
        "| Percentage:", round(student["percentage"], 2), "%"
    )

print("\nTotal Students Analyzed:", len(students))
print("Thank you for using Student Grade Analyzer!")
