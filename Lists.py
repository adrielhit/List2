# Get student name
name = input("Enter student name: ")

# Create an empty list to store grades
grades = []

# Collect 5 grades and add them to the list
for i in range(5):
    grade = float(input(f"Enter grade {i + 1}: "))
    grades.append(grade)

# Calculate the total and average using the list
total = sum(grades)
average = total / len(grades)

# Determine the letter grade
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

# Display results
print("\nStudent Name:", name)
print("Grades:", grades)
print("Average:", round(average, 2))
print("Letter Grade:", letter)
