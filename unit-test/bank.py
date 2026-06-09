
def main():
    text = value(input("Gretting: ").lower())
    print(text)


def value(greeting):
    total = 0
    object = {
    "hello": 0,
    "how you doing?": 20,
    "what's happening?": 100
    }
    for key, value in object.items():
        total += greeting.lower().count(key) * value
    return (f"${total}")


if __name__ == "__main__":
    main()