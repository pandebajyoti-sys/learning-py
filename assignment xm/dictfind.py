student = {
 "name": "Amit",
 "roll": 101,
 "department": "CSE",
 "cgpa": 8.5
}
print("Name:", student["name"])
print("CGPA:", student["cgpa"])
print ("Department:", student.get("department"))

if "email" in student:
    print("Email exists")
else:
    print("Email does not exist")