import yaml

with open('data.yaml', 'r') as f:
    data = yaml.safe_load(f)
    print(data)
"""
{'name': 'John Smith', 'age': 25, 'grander': 'man', 'address': {'street': '456 Elm st', 'city': 'London', 'nation': 'united kingdom'}}
"""

print(data['address']['street'])

# dump data to yaml file
with open('output.yaml', 'w') as f:
    yaml.dump(data, f)



# example of yaml file 


def load_yaml_file(file_path):
    try:
        with open(file_path, 'r') as file:
            return yaml.safe_load(file)
    except FileNotFoundError:
        print("File not found.")
    except yaml.YAMLError as e:
        print(f"Error loading YAML: {e}")
    return None

# 使用封装的函数
data = load_yaml_file('example.yaml')
if data:
    print(data)