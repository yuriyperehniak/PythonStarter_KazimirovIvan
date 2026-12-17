import json

myjson = '{"name": "John", "age": 30, "city": "New York"}'
mydict = json.loads(myjson)
print(mydict)

print(mydict["name"])
print(mydict["age"])
print(mydict["city"])

newjson = json.dumps(mydict, indent=4)
print(newjson)