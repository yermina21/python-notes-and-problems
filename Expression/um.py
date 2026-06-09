import re
import sys


def main():
    print(count(input("Text: ").lower()))


def count(s):
    result = re.findall(r"\bum\b",s)
    return len(result)


...


if __name__ == "__main__":
    main()