math = float(input("Enter marks for Mathematics: "))
python = float(input("Enter marks for Python: "))
chemistry = float(input("Enter marks for Chemistry: "))

total = math + python + chemistry
average = total / 3

if average >= 80:
    grade = "Grade A"
elif average >= 60:
    grade = "Grade B"
else:
    grade = "Grade C"

print("\n--- Result ---")
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
