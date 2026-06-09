"""
===============================
PYTHON EXCEPTIONS - QUICK NOTES
===============================

1. Exceptions
-------------
Exceptions are runtime errors that happen while a program is running.

Examples:
    ValueError
    TypeError
    NameError
    ZeroDivisionError

Example:
    int("cat") -> ValueError


2. try and except
-----------------
Used to prevent a program from crashing.

Syntax:

    try:
        risky code
    except ErrorType:
        handle error

Example:

    try:
        x = int(input("What's x? "))
    except ValueError:
        print("x is not an integer")


3. Why use try?
---------------
Users may enter unexpected input.

Without try:
    Program crashes

With try:
    Program handles errors safely


4. else
--------
Runs ONLY if no exception occurs.

Example:

    try:
        x = int(input("What's x? "))
    except ValueError:
        print("Invalid")
    else:
        print(f"x is {x}")


5. while True
--------------
Repeats forever until break.

Example:

    while True:
        try:
            x = int(input("What's x? "))
        except ValueError:
            print("Invalid")
        else:
            break

    print(x)


6. return inside loop
---------------------
return exits:
    - the loop
    - the function

Example:

    def get_int():
        while True:
            try:
                return int(input("x: "))
            except ValueError:
                pass


7. pass
-------
pass means:
    "Do nothing"

Useful when you want to ignore an exception.

Example:

    except ValueError:
        pass


8. Best Version
----------------

def main():
    x = get_int("What's x? ")
    print(f"x is {x}")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass


main()


9. Important Exceptions
-----------------------

ValueError:
    Wrong value type

TypeError:
    Wrong data type

NameError:
    Variable not defined

ZeroDivisionError:
    Division by zero


10. Important Ideas
-------------------

try:
    Test risky code

except:
    Handle errors

else:
    Runs if no error

pass:
    Ignore error

raise:
    Create your own exception

finally:
    Always runs


11. Common Beginner Mistake
---------------------------

BAD:

    try:
        x = int(input())
        print(x)

Better:

    try:
        x = int(input())
    except ValueError:
        print("Invalid")
    else:
        print(x)

Reason:
    Keep only risky code inside try.


12. Real-World Pattern
----------------------

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a number")


13. Key Takeaway
----------------
Errors are normal in programming.
Good programmers handle errors gracefully.
"""