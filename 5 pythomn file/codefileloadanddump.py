import json

with open("data.json", "r") as f:
    py_obj = json.load(f)
    print(type(py_obj))



import json

data = {
    "name": "Shradha",
    "age": 27,
    "isTeacher": True
}

with open("data.json", "w") as f:
    json.dump(data, f)