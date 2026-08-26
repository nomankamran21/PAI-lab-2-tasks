
students = {}


n = int(input("Enter number of students: "))


for i in range(n):
    name = input(f"\nEnter name of student {i + 1}: ")
    num_subjects = int(input("Enter number of subjects: "))

    marks = []

    for j in range(num_subjects):
        mark = float(input(f"Enter marks for subject {j + 1}: "))
        marks.append(mark)

    students[name] = marks



averages = {}

for name, marks in students.items():
    average = sum(marks) / len(marks)
    averages[name] = average
    print(f"{name}: {average:.2f}")



highest_student = max(averages, key=averages.get)
highest_average = averages[highest_student]

print(f"{highest_student} with an average of {highest_average:.2f}")


threshold = float(input("\nEnter average threshold: "))


above_threshold = [
    name for name, average in averages.items()
    if average > threshold
]

print(f"\n--- Students with Average Above {threshold} ---")

if above_threshold:
    for name in above_threshold:
        print(f"{name}: {averages[name]:.2f}")
else:
    print("No students achieved an average above the threshold.")