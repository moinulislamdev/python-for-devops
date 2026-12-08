import json

with open("students.json","r") as file:
    data = json.load(file)

# print(data)

# print(type(data))   # dict
# print(type(data["course"]))  # str
# print(type(data["active"]))   # bool
# print(type(data["students"]))     # list
# print(type(data["students"][0]))    #  dict
# print(type(data["students"][0]["skills"]))    # list
# print(type(data["students"][0]["address"]))   # dict

# print(data["course"])
# print(data["batch"])
# # print(data["students"])
# print(data["students"][0]["id"]) 
# print(data["students"][0]["name"]) 
# print(data["students"][0]["skills"]) 
# print(data["students"][0]["address"]["city"]) 

students = data["students"]
# print(len(students))


# for student in students:
#     print(f"{student["id"]}, {student["name"]}, {student["age"]}, He knows : ")
#     for skill in student["skills"]:
#         print(f"-{skill}")


# for student in students:
#     if student["cgpa"] > 3.70:
#         print(student["name"])


# search_skills = input("Enter skills name : ").lower()
# for student in students:
#     for skill in student["skills"]:
#         if skill.lower() == search_skills:
#             print(student["name"])