# 1) Using Curly Braces
student1 = {"name": "Prerak", "age": 21, "course": "ECE"}
print("Dictionary 1:", student1)

# 2) Using dict()
student2 = dict(name="Prerak", age=21, course="CSE")
print("Dictionary 2:", student2)

# 3) Creating Dictionary and Adding Items
student3 = {}
student3["name"] = "Prerak"
student3["age"] = 21
print("Dictionary 3:", student3)

# 4) Using Tuples
student4 = dict([("name", "Prerak"), ("age", 21), ("course", "ECE")])
print("Dictionary 4:", student4)

# 5) Using fromkeys()
keys = ("name", "age", "course")
student5 = dict.fromkeys(keys, None)
print("Dictionary 5:", student5)
