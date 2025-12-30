student = {"name": "Prerak", "age": 21, "course": "ECE"}
print("Original Dictionary:", student)

# i) dict()
d = dict(a=10, b=20)
print("dict():", d)

# ii) len()
print("len():", len(student))

# iii) clear()
temp = student.copy()
temp.clear()
print("clear():", temp)

# iv) get()
print("get('name'):", student.get("name"))
print("get('year', 'Not Found'):", student.get("year", "Not Found"))

# v) pop()
temp = student.copy()
print("pop('age'):", temp.pop("age"))
print("After pop:", temp)

# vi) popitem()
temp = student.copy()
print("popitem():", temp.popitem())

# vii) keys()
print("keys():", student.keys())

# viii) values()
print("values():", student.values())

# ix) items()
print("items():", student.items())

# x) copy()
copy_dict = student.copy()
print("copy():", copy_dict)

# xi) update()
copy_dict.update({"year": 3})
print("update():", copy_dict)