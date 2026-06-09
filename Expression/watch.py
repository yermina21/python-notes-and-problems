import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    
    if match := re.search(r'^<iframe(?: width="\d+" height="\d+")? src="https?://(?:www\.)?youtube\.com/embed/([\w-]{11})(?:\?si=[\w-]+)?"(?: .*?)?></iframe>$', s, re.IGNORECASE):
                          nedi = match.group(1)
                          return f"https://youtu.be/{nedi}"

    





if __name__ == "__main__":
    main()