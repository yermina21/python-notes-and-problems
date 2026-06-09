text = input("File name: ")
object = {
    ".jpg":"image/jpeg",
    ".gif":"image/gif",
    ".jpeg":"image/jpeg",
    ".pnj":"image/pnj"
}

for key, value in object.items():
    if text.endswith(key):
        print(value)
        break

else:
    print("application/octet-stream")





