words = input("camelCase: ")
add = []
for word in words:
    if word.isupper():
        add.append(f"_{word.lower()}")
    else:
        add.append(word)

print("".join(add))


