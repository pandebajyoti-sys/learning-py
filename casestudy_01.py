
students = {
    101: {"name": "Rahul", "age": 20, "course": "B.Tech CSE"},
    102: {"name": "Priya", "age": 19, "course": "B.Tech CSE"},
    103: {"name": "Amit", "age": 20, "course": "B.Tech AI/ML"}
}


marks = {
    101: [85, 78, 90, 88],
    102: [92, 85, 89, 95],
    103: [70, 75, 80, 72]
}


subjects = ("Python", "DBMS", "DSA", "Mathematics")
college_info = ("Adamas University", "B.Tech")


activities = {
    101: {"Coding Club", "Football"},
    102: {"Coding Club", "Debate Club"},
    103: {"Coding Club", "Football"}
}


for student_id in students:
    student = students[student_id]
    student_marks = marks[student_id]

    total = sum(student_marks)
    average = total / len(student_marks)

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"

    print("\n--- Student Performance Report ---")
    print("Student ID:", student_id)
    print("Name:", student["name"])
    print("Age:", student["age"])
    print("Course:", student["course"])

    for i in range(len(subjects)):
        print(subjects[i], ":", student_marks[i])

    print("Total Marks:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)
    print("Activities:", activities[student_id])


print("\nStudents participating in multiple activities:")

for student_id in activities:
    if len(activities[student_id]) > 1:
        print(students[student_id]["name"], ":", activities[student_id])


