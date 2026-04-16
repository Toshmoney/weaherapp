import json

data = '{"name" : "Mohammed", "age": 23, "city": "ilorin"}'
# converting a json data to a dictionary.
loadedData = json.loads(data)
print(loadedData["name"])

students = {
    "st1":"Mohammed",
    "st2":"Mk Punk",
    "st3":"Folashade",
}

# converting from dict to json

convertedData = json.dumps(students)
print(convertedData)

import re
text = "I am a student of kwasu"
search = re.search("^I.*kwasu$", text)
if search:
    print("Yes it's correct")
else:
    print("No, it's not!")

email = input("Enter your email: ")
emailPattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
validEmail = re.fullmatch(emailPattern, email)
if validEmail:
    print("Email is correct")
else:
    print("invalid email")
