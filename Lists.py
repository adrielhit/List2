name = input("Enter student name: ")

grades = []

for i in range(5):
    grade = float(input(f"Enter grade {i + 1}: "))
    grades.append(grade)

total = sum(grades)
average = total / len(grades)

if average >= 90:
    letter = "A"
elif average >= 80:
    letter = "B"
elif average >= 70:
    letter = "C"
elif average >= 60:
    letter = "D"
else:
    letter = "F"

print("\nStudent Name:", name)
print("Grades:", grades)
print("Average:", round(average, 2))
print("Letter Grade:", letter)
