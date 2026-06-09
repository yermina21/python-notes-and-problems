import sys
count = 0
inside = False
try:
    if len(sys.argv) == 1:
        print("Too few command-line arguments")
    elif len(sys.argv) >= 3:
        print("Too many command-line arguments")
    elif len(sys.argv) == 2:
        if not sys.argv[1].endswith(".py"):
            sys.exit("Not a Python file")
        else:
            with open(sys.argv[1], "r") as file:
                lines =file.readlines()
                for line in lines:
                    if '"""' in line:
                        inside = not inside
                        continue
                    if inside:
                        continue
                    if line.startswith("#") or line.strip() == "":
                        continue
                    count +=1

            print(count)

except FileNotFoundError:
    sys.exit("File does not exist")