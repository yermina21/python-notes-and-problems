"""
========================
CS50P Lecture 1 Notes
Conditionals in Python
========================

1. CONDITIONIALS
----------------
Conditionals allow programs to make decisions.

Python comparison operators:

>    greater than
<    less than
>=   greater than or equal to
<=   less than or equal to
==   equal to
!=   not equal to

Example:

x = 5
y = 10

if x < y:
    print("x is less than y")


2. if, elif, else
-----------------

if:
    Runs only if condition is True.

elif:
    Checks another condition if previous one was False.

else:
    Runs if all previous conditions are False.

Example:

x = int(input("x: "))
y = int(input("y: "))

if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
else:
    print("x equals y")


3. CONTROL FLOW
----------------
Programs run step-by-step.
Python checks conditions from top to bottom.


4. or
------
True if at least ONE condition is True.

Example:

if x < y or x > y:
    print("x and y are not equal")


5. and
-------
True only if BOTH conditions are True.

Example:

score = int(input("Score: "))

if score >= 90 and score <= 100:
    print("Grade: A")


Python shortcut:

if 90 <= score <= 100:
    print("Grade: A")


6. MODULO (%)
--------------
Modulo gives the remainder after division.

Examples:

4 % 2 = 0
5 % 2 = 1

Useful for checking even/odd numbers.

Example:

x = int(input("x: "))

if x % 2 == 0:
    print("Even")
else:
    print("Odd")


7. FUNCTIONS WITH CONDITIONIALS
--------------------------------

Example:

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


8. PYTHONIC STYLE
------------------
Pythonic means writing code in a clean Python way.

Better version:

def is_even(n):
    return n % 2 == 0

The expression itself already returns True or False.


9. match / case
----------------
Used like switch statements in other languages.

Example:

name = input("Name: ")

match name:
    case "Harry":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")


10. MULTIPLE VALUES IN match
-----------------------------

match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")


11. IMPORTANT IDEAS
-------------------
- Indentation matters in Python.
- Conditions return True or False.
- Use elif to avoid unnecessary checks.
- Use else as a default case.
- Write readable code.
- Simpler code is usually better.


12. BOOLEAN VALUES
-------------------
Python uses:

True
False

Example:

x = 5

print(x > 3)

Output:
True


13. BEST PRACTICES
-------------------
- Keep code simple.
- Avoid repeating conditions.
- Use functions for reusable logic.
- Make code readable.
- Use meaningful variable names.


14. SUMMARY
------------
Lecture 1 Topics:
- Conditionals
- if / elif / else
- Boolean logic
- or / and
- Modulo operator
- Functions
- Pythonic code
- match statements
"""

# =  Assignment Operator
# Used to store a value in a variable.

x = 5


# == Comparison Operator
# Used to compare two values.
# Returns True or False.

x == 5    # True
x == 10   # False


# Example

x = 5

if x == 5:
    print("Equal")


# Memory Trick
# =  -> assign value
# == -> compare values 