import json

with open("students.json", "r", encoding="utf-8") as file:
    students = json.load(file)

for student in students:
    grades = student["grades"]
    student["average"] = sum(grades) / len(grades)

with open("students_with_avg.json", "w", encoding="utf-8") as file:
    json.dump(students, file, indent=4)
