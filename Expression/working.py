import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    time = r"([1-9]|1[0-2])(:0\d|:[1-5]\d)?"
    if match := re.fullmatch(fr"{time} (AM|PM) to {time} (PM|AM)", s):
        hour1 = int(match.group(1))
        hour2 = int(match.group(4))
        minute1 = match.group(2) or ":00"
        minute2 = match.group(5) or ":00"
        #return match.group(1), match.group(2), match.group(3), match.group(4)
        if match.group(3) == "AM":
            if match.group(1) == "12" and match.group(3) == "12":
                return f"00{minute1} AM TO 12{minute2} PM"
            elif match.group(1) != "12" and match.group(3) == "12":
                return f"{hour1:02}{minute1} AM TO {hour2:02}{minute2} PM"
            elif match.group(1) == "12" and match.group(3) != "12":
                return f"00{minute1} AM TO {hour2 + 12}{minute2} PM"
            elif match.group(1) != "12" and match.group(3) != "12":
                return f"{hour1:02}{minute1} AM TO {hour2 + 12}{minute2} PM"
            
        elif match.group(3) == "PM":
            if match.group(1) == "12" and match.group(3) == "12":
                return f"12{minute1} PM TO 00{minute2} AM"
            elif match.group(1) != "12" and match.group(3) == "12":
                return f"{hour1:02}{minute1} PM TO {hour2:02}{minute2} AM"
            elif match.group(1) == "12" and match.group(3) != "12":
                return f"{hour1 + 12}{minute1} PM TO 00{minute2} AM"
            elif match.group(1) != "12" and match.group(3) != "12":
                return f"{hour1 + 12}{minute1} PM TO {hour2:02}{minute2} AM"

    
    else:
        return "invalid"
    




if __name__ == "__main__":
    main()


    """
    import re
import sys


def convert(s):
    pattern = r"^(1[0-2]|0?[1-9])(?::([0-5]\d))? (AM|PM) to (1[0-2]|0?[1-9])(?::([0-5]\d))? (AM|PM)$"

    if match := re.fullmatch(pattern, s):
        h1 = int(match.group(1))
        m1 = match.group(2) or "00"
        p1 = match.group(3)

        h2 = int(match.group(4))
        m2 = match.group(5) or "00"
        p2 = match.group(6)

        def to_24(h, m, p):
            if h == 12:
                h = 0
            if p == "PM":
                h += 12
            return f"{h:02}:{m}"

        return f"{to_24(h1, m1, p1)} to {to_24(h2, m2, p2)}"

    raise ValueError


def main():
    print(convert(input("Hours: ")))


if __name__ == "__main__":
    main()
    """