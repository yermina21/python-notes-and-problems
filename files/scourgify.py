import csv
import sys
students = []

if len(sys.argv) <= 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) >=4:
    sys.exit("Too many command-line arguments")
else:
    if not sys.argv[1].endswith(".csv") or not sys.argv[2].endswith(".csv"):
        sys.exit("Could not read invalid_file.csv") 
    else:
        with open(sys.argv[1]) as file:
            reader = csv.DictReader(file)
            for row in reader: 
                dic= row.values()
                name = list(dic)[0]
                first,last = name.split(",")
                house = list(dic)[1]
                students.append({"first":first, "last":last, "house":house})

        with open(sys.argv[2], "w",newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
            for student in students:
               writer.writeheader()
               writer.writerow({"first":student["first"], "last":student["last"], "house":student["house"]})