# Mutable Keys and TypeError demonstration

# String as key
try:
    dict_str = {"name": "Prerak"}
    print("String key :", dict_str)
except TypeError as e:
    print("String key caused TypeError:", e)

# Tuple as key
try:
    dict_tuple = {("CS", 53): "Computer Science"}
    print("Tuple key :", dict_tuple)
except TypeError as e:
    print("Tuple key caused TypeError:", e)

# List as key
try:
    dict_list = {[1, 2, 3]: "Numbers"}
    print("List key works:", dict_list)
except TypeError as e:
    print("List key caused TypeError:", e)

# Dictionary as key
try:
    dict_dict = {{'a': 1}: "inside dictionary"}
    print("Dictionary key works:", dict_dict)
except TypeError as e:
    print("Dictionary key caused TypeError:", e)