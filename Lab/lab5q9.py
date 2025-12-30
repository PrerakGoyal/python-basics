import json

# Q9. Dictionary vs JSON Serialization

# Make a nested dict with mixed data types
d = {
    "name": "Prerak",
    "age": 20,
    "skills": ["Python", "C++", "Financial Advisor"],
    "details": {"city": "Pune", "active": True, "score": 9.5}
}

# 1. Serialize (dict → JSON string)
j = json.dumps(d, indent=4)
print("Serialized JSON:\n", j)

# 2. Deserialize (JSON string → dict)
r = json.loads(j)
print("\nDeserialized dict:\n", r)

# 3. Change order and values
d2 = {
    "age": 25,
    "name": "Harry",
    "details": {"city": "New York", "active": True, "score": 9.5},
    "skills": ["Python", "C++", "Data Analysis"]
}

# Compare serialized results
print("\nSame order (no sorting)?",
      json.dumps(d) == json.dumps(d2))

print("Same order if sorted by keys?",
      json.dumps(d, sort_keys=True) == json.dumps(d2, sort_keys=True))
