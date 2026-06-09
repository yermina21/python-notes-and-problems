import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    if match := re.search(r"^((0|[1-9]\d?)|(1\d\d)|(2[0-4]\d)|(25[0-5]))\.((0|[1-9]\d?)|(1\d\d)|(2[0-4]\d)|(25[0-5]))\.((0|[1-9]\d?)|(1\d\d)|(2[0-4]\d)|(25[0-5]))\.((0|[1-9]\d?)|(1\d\d)|(2[0-4]\d)|(25[0-5]))$", ip):
        return "valid"
    else:
        return "invalid"


...


if __name__ == "__main__":
    main()