emojis = {
    "happy": "😊",
    "sad": "😢",
    "fire": "🔥",
    "heart": "❤️"
}

text = input("")
splits = text.split(" ")
none = []
for split in splits:
    if split in emojis:
       none.append(emojis[split])
    else:
        none.append(split)
print(" ".join(none))

#result = [emojis.get(word, word) for word in text.split()]


