import json

json_data = open("person.json", "r")
data = json.load(json_data)
json_data.close()

print(data)
