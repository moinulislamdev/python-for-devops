# import json

# with open("students.json","r") as file:
#     data = json.load(file)

# new_student = {
#     "id" : 111,
#     "name" : "Md. Moinul Islam",
#     "age" : 25,
#     "cgpa" : 3.44,
#     "skills" : ["Linux", "Docker", "HTML"],
#     "address" : {
#         "city" : "Bogura",
#         "country" : "Bangladesh"
#     }
# }

# data["students"].append(new_student)

# with open("students.json","w") as file:
#     json.dump(data, file, indent=4)

# print("Student added successfully!")


import json

with open("students.json", "r") as file:
    data = json.load(file)

new_student = {
    "id" : 1001,
    "name" : "Mohin",
    "age" : 101,
    "cgpa" : 3.55,
    "skills" : ["Java", "Go", ".NET"],
    "address" : {
        "city" : "Moha Varat",
        "country" : "India"
    }
}

data["students"].append(new_student)


with open("students.json", "w") as file:
    json.dump(data, file, indent=4)

print("Student added successfully")

print(data)