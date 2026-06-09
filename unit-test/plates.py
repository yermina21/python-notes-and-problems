def main():
    plate = input("Plate: ").upper()
    if is_valid(plate):
        print("Valid")
    else: 
        print("Invalid")


def is_valid(s):
    if not s.isalnum():
        return False
    for i in range(len(s)):
        if 2 <=len(s)<= 6:
            if s[i].isdigit():
                try:
                    if s[i] == "0":
                        return False
                    elif s[i+1].isalpha() and s[i-1].isalpha():
                        return False
                    elif s[len(s)-2] == s[i] and s[i+1].isdigit():
                         return True
                except IndexError:
                    return True
                else:
                   return False
                
                
if __name__ == "__main__":
    main()


"""
def main():
    plate = input("Plate: ")

    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):

    # Length must be between 2 and 6
    if not 2 <= len(s) <= 6:
        return False

    # First two characters must be letters
    if not s[:2].isalpha():
        return False

    # Only letters and numbers allowed
    if not s.isalnum():
        return False

    # Check numbers
    for i in range(len(s)):

        # If character is a digit
        if s[i].isdigit():

            # First number cannot be 0
            if s[i] == "0":
                return False

            # Everything after first digit must also be digits
            if not s[i:].isdigit():
                return False

            # Stop checking after first number
            break

    return True


main()
"""