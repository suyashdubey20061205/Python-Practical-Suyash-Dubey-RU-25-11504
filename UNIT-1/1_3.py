
n = int(input("Enter number of students: "))

students = []

# Accept student details
for i in range(n):
    print("\nStudent", i + 1)
    roll = int(input("Enter roll number: "))
    name = input("Enter name: ")

    marks = tuple(
        int(input(f"Enter marks for subject {j+1}: "))
        for j in range(4)
    )

    students.append((roll, name, marks))

# Convert list into immutable nested tuple
students = tuple(students)

print("\n========== STUDENT GRADEBOOK ==========")

results = []
subject_totals = [0, 0, 0, 0]
pass_count = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = 'A'
    elif percentage >= 75:
        grade = 'B'
    elif percentage >= 60:
        grade = 'C'
    elif percentage >= 40:
        grade = 'D'
    else:
        grade = 'F'

    if all(m >= 35 for m in marks):
        pass_count += 1

    for j in range(4):
        subject_totals[j] += marks[j]

    results.append((roll, name, total, percentage, grade))

    print(f"\nRoll No: {roll}")
    print(f"Name: {name}")
    print(f"Total: {total}/400")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")

# Sort students by percentage
ranked = sorted(results, key=lambda x: x[3], reverse=True)

# Class topper and lowest scorer
topper = ranked[0]
lowest = ranked[-1]

print("\n========== CLASS ANALYTICS ==========")

print("\nClass Topper:")
print(f"{topper[1]} - {topper[3]:.2f}%")

print("\nLowest Scorer:")
print(f"{lowest[1]} - {lowest[3]:.2f}%")

# Subject-wise averages
print("\nSubject-wise Averages:")
for i in range(4):
    avg = subject_totals[i] / n
    print(f"Subject {i+1}: {avg:.2f}")

print("\nStudents Passing All Subjects:", pass_count)

# Ranked tuple of student names
ranked_names = tuple(student[1] for student in ranked)

print("\nRanked Students:")
for i, name in enumerate(ranked_names, 1):
    print(f"{i}. {name}")

print("\nRanked Tuple:", ranked_names)
