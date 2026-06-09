import re
import sys


def main():
    print(validate(input("What is your email address? ")))


def validate(e):
    if match := re.search(r"^[a-zA-Z0-9.!#$%&'*+\/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$", e):
        return "valid"
    else:
        return "invalid"


...


if __name__ == "__main__":
    main()