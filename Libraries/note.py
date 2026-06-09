# ==========================================
# CS50 Python - Lecture 4 Notes
# Topic: Libraries
# ==========================================

# ------------------------------------------
# 1. LIBRARIES
# ------------------------------------------
# Libraries are reusable code written by you
# or others that can be imported into programs.

# Import entire module:
import random

# Import specific function:
from random import choice


# ------------------------------------------
# 2. RANDOM MODULE
# ------------------------------------------

# random.choice(seq)
# Select random item from list

coin = choice(["heads", "tails"])
print(coin)


# random.randint(a, b)
# Random integer between a and b

number = random.randint(1, 10)
print(number)


# random.shuffle(list)
# Shuffle list IN PLACE

cards = ["jack", "queen", "king"]

random.shuffle(cards)

for card in cards:
    print(card)


# ------------------------------------------
# 3. STATISTICS MODULE
# ------------------------------------------

import statistics

average = statistics.mean([100, 90])

print(average)

# Useful functions:
# mean()
# median()
# mode()
# stdev()
# variance()


# ------------------------------------------
# 4. COMMAND-LINE ARGUMENTS
# ------------------------------------------

import sys

# argv = values typed after filename

# Example:
# python name.py David

print(sys.argv)

# sys.argv[0] → file name
# sys.argv[1] → first input

if len(sys.argv) < 2:
    sys.exit("Too few arguments")

print("Hello,", sys.argv[1])


# ------------------------------------------
# 5. SLICE
# ------------------------------------------

# Syntax:
# list[start:end]

names = ["program.py", "David", "John"]

for name in names[1:]:
    print(name)

# [1:] → start at index 1 to end


# ------------------------------------------
# 6. PACKAGES
# ------------------------------------------

# Third-party libraries installed using pip

# Install:
# pip install cowsay

import cowsay

cowsay.cow("Hello")


# Other example:
cowsay.trex("Hello")


# ------------------------------------------
# 7. APIs
# ------------------------------------------

# APIs allow programs to communicate

# Install:
# pip install requests

import requests

response = requests.get(
    "https://itunes.apple.com/search?entity=song&limit=1&term=weezer"
)

print(response.json())


# ------------------------------------------
# 8. JSON
# ------------------------------------------

import json

# Pretty print JSON

data = {
    "name": "David",
    "age": 35
}

print(
    json.dumps(
        data,
        indent=2
    )
)


# ------------------------------------------
# 9. MAKING YOUR OWN LIBRARY
# ------------------------------------------

# sayings.py

def hello(name):
    print(f"hello, {name}")

def goodbye(name):
    print(f"goodbye, {name}")


# another file:

from sayings import goodbye

goodbye("Ermias")


# ------------------------------------------
# SUMMARY
# ------------------------------------------

# import → load module

# random
# choice()
# randint()
# shuffle()

# statistics
# mean()

# sys
# argv
# exit()

# slicing
# [1:]

# pip
# install packages

# requests
# access APIs

# json
# read/write JSON

# create reusable modules

# ==========================================
# END OF LECTURE 4
# ==========================================    