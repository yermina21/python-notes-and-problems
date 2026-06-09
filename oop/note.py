"""
====================================================
CS50 PYTHON – LECTURE 8 NOTES
OBJECT-ORIENTED PROGRAMMING (OOP)
====================================================

1. OBJECT-ORIENTED PROGRAMMING (OOP)
-----------------------------------
Procedural Programming:
- Executes code step by step using functions.

Object-Oriented Programming:
- Organizes code into OBJECTS.
- Objects contain:
    • Attributes (data)
    • Methods (functions)

Example:
student.name
student.house


====================================================
2. TUPLE, LIST, DICTIONARY
====================================================

Tuple (Immutable):
------------------
student = ("Harry", "Gryffindor")

print(student[0])

Cannot modify:
student[1] = "Ravenclaw"   # ERROR


List (Mutable):
---------------
student = ["Harry", "Gryffindor"]

student[1] = "Ravenclaw"


Dictionary (Key → Value):
-------------------------
student = {
    "name": "Harry",
    "house": "Gryffindor"
}

print(student["name"])


====================================================
3. CLASSES
====================================================

Class:
- Blueprint for creating objects.

Object:
- Instance created from class.

Example:

class Student:
    pass

student = Student()


Class with constructor:

class Student:

    def __init__(self, name, house):
        self.name = name
        self.house = house


student = Student("Harry", "Gryffindor")

print(student.name)


Important:
self
→ current object


====================================================
4. METHODS
====================================================

Methods:
- Functions inside classes.

Example:

class Student:

    def __init__(self, name):
        self.name = name

    def hello(self):
        print("Hello")

s = Student("Harry")

s.hello()


====================================================
5. __str__ METHOD
====================================================

Controls object output.

Example:

class Student:

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name


s = Student("Harry")

print(s)

Output:
Harry


====================================================
6. raise (EXCEPTIONS)
====================================================

Used to create errors manually.

Example:

class Student:

    def __init__(self, name):

        if not name:
            raise ValueError(
                "Missing name"
            )

        self.name = name


Possible exceptions:
--------------------
ValueError
TypeError
EOFError
KeyError
NameError


====================================================
7. PROPERTIES (DECORATORS)
====================================================

Decorator:
- Starts with @

@property
→ getter

@value.setter
→ setter


Example:

class Student:

    def __init__(self, house):
        self.house = house

    @property
    def house(self):
        return self._house

    @house.setter
    def house(self, house):

        if house not in [
            "Gryffindor",
            "Ravenclaw"
        ]:
            raise ValueError()

        self._house = house


Purpose:
- Protect data
- Validate values


====================================================
8. BUILT-IN CLASSES
====================================================

Everything in Python is an object.

Examples:

print(type(50))
# int

print(type("hello"))
# str

print(type([]))
# list

print(type({}))
# dict


====================================================
9. CLASS METHODS
====================================================

Works on class itself.

Decorator:
@classmethod

Uses:
cls

Example:

class Hat:

    houses = [
        "Gryffindor",
        "Ravenclaw"
    ]

    @classmethod
    def sort(cls, name):
        print(
            name,
            cls.houses[0]
        )

Hat.sort("Harry")


Difference:
self → object
cls → class


====================================================
10. STATIC METHODS
====================================================

Decorator:
@staticmethod

- Does not use self
- Does not use cls

Example:

class Math:

    @staticmethod
    def add(a, b):
        return a + b

print(
    Math.add(2,3)
)


====================================================
11. INHERITANCE
====================================================

Child class gets
methods from parent.

Example:

class Wizard:

    def __init__(self, name):
        self.name = name


class Student(Wizard):

    def __init__(
        self,
        name,
        house
    ):
        super().__init__(
            name
        )

        self.house = house


student = Student(
    "Harry",
    "Gryffindor"
)

super()
→ call parent class


====================================================
12. EXCEPTION HIERARCHY
====================================================

BaseException
|
+-- Exception
     |
     +-- ValueError
     +-- TypeError
     +-- EOFError
     +-- KeyError
     +-- SyntaxError


====================================================
13. OPERATOR OVERLOADING
====================================================

Customize operators.

Example:

class Vault:

    def __init__(
        self,
        money
    ):
        self.money = money

    def __add__(
        self,
        other
    ):
        return Vault(
            self.money
            +
            other.money
        )

    def __str__(
        self
    ):
        return str(
            self.money
        )


a = Vault(10)
b = Vault(20)

print(a + b)

Output:
30


====================================================
14. IMPORTANT TERMS
====================================================

Class
→ blueprint

Object
→ instance

Attribute
→ variable

Method
→ function

Constructor
→ __init__

Getter
→ @property

Setter
→ @x.setter

Inheritance
→ child gets parent features

Encapsulation
→ protect data

Operator Overloading
→ customize + - * etc.


====================================================
SHORT MEMORY TRICK
====================================================

Class  → Create
Object → Use
Method → Action
Property → Protect
Inheritance → Reuse
Overloading → Customize

====================================================
END OF LECTURE 8
====================================================
"""