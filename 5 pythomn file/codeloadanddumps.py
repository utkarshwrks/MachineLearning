import json

json_str = '{"name": "Shradha", "isTeacher": true}'

py_obj = json.loads(json_str)

print(type(py_obj))


import json

py_obj = {
    "name": "Shradha",
    "isTeacher": True
}

json_str = json.dumps(py_obj)

print(type(json_str), json_str)