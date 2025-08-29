import json

date = {"name": "John", "age": 30, "city": "New York"}
json_str = json.dumps(date)
print(json_str)  # {"name": "John", "age": 30, "city": "New York"}

data = json.loads(json_str)
print(data['name'])  # John

with open('data.json', 'w') as f:
    json.dump(date, f,sort_keys=True,indent=4)

with open('data.json', 'r') as f:
    data = json.load(f)
    print(data)  # {'name': 'John', 'age': 30, 'city': 'New York'}


