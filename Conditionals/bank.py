text = input("Gretting: ").lower()
object = {
    "hello": 0,
    "how you doing?": 20,
    "what's happening?": 100

}
total = 0

for key, value in object.items():
    total += text.count(key) * value
print(f"${total}")
