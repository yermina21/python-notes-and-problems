import sys
import csv
from tabulate import tabulate

try:
    if len(sys.argv) == 1:
        print("Too few command-line arguments")
    elif len(sys.argv) >= 3:
        print("Too many command-line arguments")
    elif len(sys.argv) == 2:
        if not sys.argv[1].endswith(".csv"):
            sys.exit("Not a CSV file")
        else:
            with open(sys.argv[1], "r") as file:
                lines = csv.reader()
                headers = next(lines)
                print(tabulate(lines, headers, tablefmt="grid"))

except FileNotFoundError:
    sys.exit("File does not exist")