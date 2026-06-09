
def main():
    text = shorten(input("Input: ").lower())
    print(text)


def shorten(word):
    table = str.maketrans("", "", "aeiou")
    return (word.lower().translate(table))


if __name__ == "__main__":
    main()

"""
table = str.maketrans("", "", "aeiou")
print(text.translate(table))

"""