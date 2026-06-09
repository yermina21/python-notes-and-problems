"""
name = input("names: ")

with open("names.txt", "a") as file:
    file.write(f"{name}\n")
"""

"""
with open("names.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    print(f"hello {line}", end = "")

"""


"""
with open("students.csv") as file:
    for line in file:
        row = line.rstrip().split(",")
        print(f"{row[0]} is in {row[1]}")

"""

"""

students = []

with open("students.csv") as file:
    for line in file:
        name,house = line.rstrip().split(",")
        student = {}
        student["name"] = name
        student["house"] = house
        students.append(student)

for student in sorted(students, key =lambda item:item["name"]):
    print(f"{student['name']} is in {student['house']}")
"""

"""
with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        students.append(f"{name} is in {house}")

for student in sorted(students):
    print(student)
"""
count = 0 
with open("lis.py", "r") as file:
    lines =file.readlines()
    for line in lines:
        if line.startswith("#") or line.strip() == "":
            count +=1
    print(len(lines)-count)