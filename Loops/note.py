# =========================
# LECTURE 2 SHORT NOTES
# Loops, Lists, Dicts
# =========================


# -------------------------
# LOOPS
# -------------------------

# Loops repeat code multiple times.

# while loop
i = 0
while i < 3:
    print("meow")
    i += 1

# for loop
for _ in range(3):
    print("meow")


# -------------------------
# range()
# -------------------------

# range(3) gives:
# 0, 1, 2

for i in range(3):
    print(i)


# -------------------------
# _ UNDERSCORE
# -------------------------

# _ means variable is unused

for _ in range(3):
    print("hello")


# -------------------------
# break and continue
# -------------------------

# break -> exits loop
# continue -> skips current iteration

for i in range(5):
    if i == 3:
        break
    print(i)

for i in range(5):
    if i == 2:
        continue
    print(i)


# -------------------------
# INPUT VALIDATION
# -------------------------

while True:
    n = int(input("Number: "))
    if n > 0:
        break


# -------------------------
# LISTS
# -------------------------

students = ["Harry", "Hermione", "Ron"]

print(students[0])

for student in students:
    print(student)


# -------------------------
# len()
# -------------------------

# len() returns length

print(len(students))

for i in range(len(students)):
    print(i, students[i])


# -------------------------
# DICTIONARIES (dict)
# -------------------------

students = {
    "Harry": "Gryffindor",
    "Draco": "Slytherin"
}

print(students["Harry"])

for student in students:
    print(student, students[student])


# -------------------------
# LIST OF DICTS
# -------------------------

students = [
    {"name": "Harry", "house": "Gryffindor"},
    {"name": "Draco", "house": "Slytherin"}
]

for student in students:
    print(student["name"], student["house"])


# -------------------------
# NESTED LOOPS
# -------------------------

for i in range(3):
    for j in range(3):
        print("#", end="")
    print()


# -------------------------
# FUNCTIONS WITH LOOPS
# -------------------------

def print_row(width):
    print("#" * width)

def print_square(size):
    for _ in range(size):
        print_row(size)

print_square(3)