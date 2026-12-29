marks={
    "Python": 85,
    "Java": 90,
    "C++": 88,
    "DBMS": 92,
    "EVS": 80
}

del marks["Java"]
marks.pop("C++")
marks.popitem()

print(marks)