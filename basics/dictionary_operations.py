# dictionary_operations.py
# Demonstrates dictionary creation and common dictionary operations

# Dictionary definition
student = {
    "name": "Prerak",
    "age": 20,
    "branch": "ECE"
}

# i) Access values
print("Name:", student["name"])

# ii) Add / update value
student["college"] = "IIIT"
print("After adding college:", student)

# iii) keys()
print("Keys:", student.keys())

# iv) values()
print("Values:", student.values())

# v) items()
print("Items:", student.items())

# vi) pop()
student.pop("age")
print("After pop:", student)

# vii) get()
print("Branch:", student.get("branch"))

# viii) clear() (demonstration only)
temp_dict = student.copy()
temp_dict.clear()
print("Cleared dictionary:", temp_dict)
