dict1 = {"A": 10, "B": 20, "C": 30}
dict2 = {"B": 40, "C": 50, "F": 60} 

merged=dict1.copy()
merged.update(dict2)
print(merged)