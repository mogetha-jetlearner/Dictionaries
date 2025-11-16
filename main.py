dict = {"name":"Mogetha", "age":13, "country":"England"}
print(dict)

print(dict["name"])
print(dict["age"])

for k in dict:
    print("{} : {}".format(k, dict[k]))

print(dict.keys())
print(dict.values())
print(dict.items())
dict.pop("age")
print(dict)

info = {
    "name" : "Mogetha",
    "scores" : ["90", "87", "92"],
    "details" : {"city" : "London", "pet" : "cat"}

}

info["age"] = 13
print(info)

students = {
    "Amy" : 82,
    "John" : 73,
    "Lucy" : 93,
    "Mark" : 61,
    "Maya" : 98
}

students["Andrew"] = 77
students.pop("Mark")

print(students.keys())
print(students.values())

for k in students:
    print("{} - {}".format(k, students[k]))

