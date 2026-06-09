vowels = ["a","e","i","o","u"]
texts = input("Input: ")
none = ""

for text in texts:
    if text in vowels:
        none +=""
    else:
        none +=text

print(none)

table = str.maketrans("", "", "aeiou")
print(text.translate(table))


"""
text = input("Input: ")

for letter in text:
    if letter.lower() not in ["a", "e", "i", "o", "u"]:
        print(letter, end="")

print()

"""


"""
texts = input("Input: ")
table = str.maketrans("", "", "aeiou")
print(texts.translate(table))

"""


