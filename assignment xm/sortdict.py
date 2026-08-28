marks = {
 "Amit": 85,
 "Riya": 92,
 "Rahul": 76,
 "Sneha": 95,
 "Ankit": 88
} 
by_name = dict(sorted(marks.items()))

print("Sorted by Name:")
print(by_name)

ascending= dict(sorted(marks.items(),
 key=lambda x: x[1]))
print("Sorted by Marks (Ascending):")
print(ascending)

descending= dict(sorted(marks.items(),
 key=lambda x: x[1], reverse=True))
print("Sorted by Marks (descending):")
print(descending)