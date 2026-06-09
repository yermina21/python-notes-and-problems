# =====================================================
# CS50 Python – Lecture 5 Notes
# Topic: Unit Tests, assert, pytest, __init__.py
# =====================================================


# -----------------------------------------------------
# 1. UNIT TESTS
# -----------------------------------------------------
# Unit testing = testing individual functions separately
# to verify they work correctly.

# Example:
def square(n):
    return n * n


# -----------------------------------------------------
# 2. ASSERT
# -----------------------------------------------------
# assert checks if a condition is True.
# If False → AssertionError.

assert square(2) == 4
assert square(3) == 9

# Syntax:
# assert condition


# -----------------------------------------------------
# 3. PYTEST
# -----------------------------------------------------
# pytest = third-party testing framework

# Install:
# pip install pytest

# Run:
# pytest
# or
# python -m pytest


# Example file:
#
# calculator.py
#
# def square(n):
#     return n * n


# test_calculator.py

from calculator import square


def test_positive():
    assert square(2) == 4
    assert square(3) == 9


def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9


def test_zero():
    assert square(0) == 0


# Run:
# pytest test_calculator.py


# -----------------------------------------------------
# 4. TESTING EXCEPTIONS
# -----------------------------------------------------

import pytest


def test_string():
    with pytest.raises(TypeError):
        square("cat")


# Syntax:
#
# with pytest.raises(ErrorType):
#     code


# -----------------------------------------------------
# 5. TESTING STRINGS
# -----------------------------------------------------

# hello.py

def hello(to="world"):
    return f"hello, {to}"


# test_hello.py

from hello import hello


def test_default():
    assert hello() == "hello, world"


def test_argument():
    assert hello("David") == "hello, David"


# IMPORTANT:
# Functions should RETURN values
# instead of PRINTING if you want to test them.


# -----------------------------------------------------
# 6. ORGANIZING TESTS INTO FOLDERS
# -----------------------------------------------------

# Project structure:

"""
project/

hello.py

test/
│
├── __init__.py
└── test_hello.py
"""


# Create folder:
# mkdir test

# Create files:
# code test/test_hello.py
# code test/__init__.py


# __init__.py
# tells Python this folder is a package


# Example:

# test/__init__.py

# (empty)


# Run all tests:

# pytest test


# -----------------------------------------------------
# 7. IMPORT FROM __init__.py
# -----------------------------------------------------

# Structure:

"""
cal/
│
├── __init__.py
├── hello.py
└── math.py
"""


# __init__.py

# from .hello import hello
# from .math import add


# Usage:

# from cal import hello


# -----------------------------------------------------
# 8. GOOD TESTING RULES
# -----------------------------------------------------

# ✔ Test positive values
# ✔ Test negative values
# ✔ Test zero
# ✔ Test invalid inputs
# ✔ Separate tests into functions
# ✔ Use pytest


# Commands Summary:
#
# pytest
# pytest test_file.py
# python -m pytest
# pip install pytest
#
# =====================================================