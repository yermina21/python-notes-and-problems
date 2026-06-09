import re
from datetime import datetime
from num2words import num2words

now = datetime.now()
year = now.year
month = now.month
day = now.day


def main():
    text = input("Date of Birth: ")
    if match := re.search(r"(\d\d\d\d)-(0[1-9]|1[0-2])-(0[1-9]|[1-2]\d|30)", text):
        y = int(match.group(1))
        m = int(match.group(2)) 
        d = int(match.group(3))
        dy = abs((year - y) * 24 * 60)
        dm = abs((month - m) * 30 * 60)
        dd = abs((day - d)* 24 * 60)
        total = round(dy + dm + dd)
        print(num2words(total))
       


...


if __name__ == "__main__":
    main()